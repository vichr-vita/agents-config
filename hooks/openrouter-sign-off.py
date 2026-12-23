#!/usr/bin/env -S python3 -I
"""Claude Code PreToolUse hook that asks before a call runs or selects an OpenRouter model.

Claude Code sends the tool call as JSON on stdin. The hook prints an "ask" decision when the call
would use OpenRouter or when it cannot tell, and prints nothing for every other call.
README.md gives the settings.json entry that registers it.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import sys


OPENCODE = {"opencode", "opencode-ai"}
# OpenCode subcommands that never send a prompt to a model.
OPENCODE_MANAGEMENT = {
    "auth", "debug", "machine", "mcp", "models", "pair", "plugin", "reload", "service", "session",
    "stats", "uninstall", "update", "upgrade",
}
SHELLS = {"bash", "dash", "fish", "ksh", "sh", "zsh"}
# Commands that run another command given in their arguments.
WRAPPERS = {
    "builtin", "bunx", "command", "doas", "env", "eval", "exec", "flock", "ionice", "nice", "nohup",
    "npx", "parallel", "rtk", "screen", "script", "setsid", "ssh", "stdbuf", "sudo", "systemd-run",
    "time", "timeout", "tmux", "uwsm", "uwsm-app", "watch", "xargs",
}
PACKAGE_RUNNERS = {"bun", "mise", "npm", "pnpm", "yarn"}
# Commands that only read or print their arguments, so a mention of OpenCode in them is text.
READERS = {
    "awk", "bat", "cat", "echo", "gh", "git", "grep", "head", "jq", "ls", "man", "pgrep", "pkill",
    "printf", "rg", "sed", "tail", "type", "whereis", "which",
}
HTTP_CLIENTS = {"curl", "http", "https", "wget", "xh"}
SHELL_KEYWORDS = {"!", "do", "elif", "else", "export", "if", "then", "until", "while", "{"}

ASSIGNMENT = re.compile(r"[A-Za-z_]\w*\+?=")
LITERAL_MODEL = re.compile(r"[\w.-]+/[\w./:@#-]+")
OPENROUTER_API = re.compile(r"openrouter\.ai/api(?!/v1/(?:models|key|credits)\b)", re.I)
SUBSCRIPTION_INSTANCE = re.compile(r"claude|codex", re.I)
MODEL_CATALOG_INSTANCE = re.compile(r"opencode|\bpi\b", re.I)

T3_TOOL = re.compile(r"mcp__t3.*?__(\w+)")
T3_SELECTION_KEYS = {"defaultModelSelection", "modelSelection", "target"}
T3_INSTANCE_KEYS = ("driverKind", "provider", "providerInstanceId", "instanceId")
T3_STORED_MODEL = {
    "threadId": "SELECT json_extract(payload_json, '$.modelSelection') FROM orchestration_v2_projection_threads WHERE thread_id = ?",
    "taskId": "SELECT model_selection_json FROM scheduled_tasks WHERE task_id = ?",
}


class Command:
    """One simple shell command: its unquoted words and the text it reads from stdin."""

    def __init__(self) -> None:
        self.words: list[str] = []
        self.stdin: list[str] = []


class ShellScanner:
    """Split shell source into simple commands, including those inside substitutions."""

    def __init__(self, source: str) -> None:
        self.source = source
        self.position = 0
        self.commands: list[Command] = []
        self.pending_heredocs: list[tuple[Command, str, bool]] = []

    def scan(self, closer: str = "") -> list[Command]:
        """Read commands up to the closing character, or to the end of the source without one."""
        source = self.source
        command = Command()
        word: str | None = None
        redirect = ""

        def end_word() -> None:
            nonlocal word, redirect
            if word is None:
                return
            if redirect == "<<<":
                command.stdin.append(word)
            elif not redirect:
                command.words.append(word)
            word, redirect = None, ""

        def end_command() -> None:
            nonlocal command, redirect
            end_word()
            redirect = ""
            if command.words or command.stdin:
                self.commands.append(command)
            command = Command()

        while self.position < len(source):
            char = source[self.position]
            rest = source[self.position:self.position + 3]
            if closer and char == closer:
                self.position += 1
                end_command()
                return self.commands
            if char == "\\":
                if rest[1:2] != "\n":
                    word = (word or "") + rest[1:2]
                self.position += 2
            elif char == "'":
                word = (word or "") + self.until("'")
            elif rest.startswith("$'"):
                self.position += 1
                word = (word or "") + self.ansi_quoted()
            elif char == '"' or rest.startswith('$"'):
                self.position += 1 if char == '"' else 2
                word = (word or "") + self.expanded_text('"')
            elif rest.startswith("$(") or char == "`":
                word = (word or "") + self.substitution()
            elif char == "#" and word is None:
                end = source.find("\n", self.position)
                self.position = len(source) if end < 0 else end
            elif rest.startswith("<<") and rest != "<<<":
                end_word()
                self.heredoc_start(command)
            elif rest[:2] in ("<(", ">("):
                word = (word or "") + self.substitution()
            elif char in "<>" or rest.startswith("&>"):
                if word is not None and word.isdigit():
                    word = None
                end_word()
                redirect = re.match(r"<<<|&>>|&>|>>|>&|>\||<&|<>|[<>]", rest).group()
                self.position += len(redirect)
            elif char in ";&|()\n":
                end_command()
                self.position += 1
                if char == "(":
                    self.scan(")")
                elif char == "\n":
                    self.read_heredocs()
            elif char.isspace():
                end_word()
                self.position += 1
            else:
                word = (word or "") + char
                self.position += 1
        if closer:
            raise ValueError(f"unclosed {closer}")
        end_command()
        return self.commands

    def until(self, quote: str) -> str:
        end = self.source.index(quote, self.position + 1)
        text = self.source[self.position + 1:end]
        self.position = end + 1
        return text

    def ansi_quoted(self) -> str:
        match = re.compile(r"'((?:[^'\\]|\\.)*)'", re.S).match(self.source, self.position)
        if match is None:
            raise ValueError("unclosed $'")
        self.position = match.end()
        return match[1].encode("latin-1", "backslashreplace").decode("unicode_escape")

    def expanded_text(self, closer: str = "") -> str:
        """Read double-quoted text, or an unquoted heredoc body without a closer, and scan its substitutions."""
        text = ""
        while self.position < len(self.source):
            char = self.source[self.position]
            following = self.source[self.position + 1:self.position + 2]
            if char == closer:
                self.position += 1
                return text
            if char == "\\":
                text += "" if following == "\n" else following if following in '"\\$`' else char + following
                self.position += 2
            elif char == "`" or char == "$" and following == "(":
                text += self.substitution()
            else:
                text += char
                self.position += 1
        if closer:
            raise ValueError(f"unclosed {closer}")
        return text

    def substitution(self) -> str:
        """Scan a command or process substitution and return its source, which keeps the word dynamic."""
        start = self.position
        if self.source[start] == "`":
            inner = re.compile(r"`((?:[^`\\]|\\.)*)`", re.S).match(self.source, start)
            if inner is None:
                raise ValueError("unclosed `")
            self.position = inner.end()
            self.commands += shell_commands(re.sub(r"\\([`\\$])", r"\1", inner[1]))
        else:
            self.position += 2
            self.scan(")")
        return self.source[start:self.position]

    def heredoc_start(self, command: Command) -> None:
        match = re.compile(r"<<-?[ \t]*(\\?[\w.-]+|'[^'\n]*'|\"[^\"\n]*\")").match(self.source, self.position)
        if match is None:
            raise ValueError("unsupported heredoc delimiter")
        self.position = match.end()
        delimiter = match[1].strip("\\'\"")
        self.pending_heredocs.append((command, delimiter, delimiter != match[1]))

    def read_heredocs(self) -> None:
        for command, delimiter, quoted in self.pending_heredocs:
            end = re.compile(rf"^\t*{re.escape(delimiter)}$", re.M).search(self.source, self.position)
            if end is None:
                raise ValueError(f"unclosed heredoc {delimiter}")
            body = self.source[self.position:end.start()]
            self.position = end.end()
            command.stdin.append(body)
            if not quoted:
                expansion = ShellScanner(body)
                expansion.expanded_text()
                self.commands += expansion.commands
        self.pending_heredocs = []


def shell_commands(source: str) -> list[Command]:
    return ShellScanner(source).scan()


def program(word: str) -> str:
    """Return the program a command word names, without its directory or npm version."""
    return re.sub(r"(?<=.)@[\w.^~-]+$", "", word.rsplit("/", 1)[-1])


def shell_reason(source: str) -> str | None:
    """Explain why shell source needs approval, or return None."""
    try:
        commands = shell_commands(source)
    except ValueError:
        if re.search(r"opencode|openrouter", re.sub(r"[\\'\"]", "", source), re.I):
            return "the shell command mentions OpenCode or OpenRouter and could not be parsed"
        return None
    variables = dict(
        word.split("=", 1) for command in commands for word in command.words if ASSIGNMENT.match(word)
    )
    pipes_into_shell = False
    for command in commands:
        words = [re.sub(r"\$\{?(\w+)\}?", lambda name: variables.get(name[1], name[0]), word) for word in command.words]
        reason = command_reason(words)
        if reason:
            return reason
        shell = next((index for index, word in enumerate(words) if program(word) in SHELLS | {"ssh"}), None)
        if shell is not None:
            for script in command.stdin:
                if reason := shell_reason(script):
                    return reason
            pipes_into_shell |= not command.stdin and all(word.startswith("-") for word in words[shell + 1:])
    if pipes_into_shell:
        # The shell may read what another command in the pipeline prints.
        for command in commands:
            for script in command.stdin + [word for word in command.words if " " in word]:
                if reason := shell_reason(script):
                    return reason
    return None


def command_reason(words: list[str]) -> str | None:
    """Explain why one simple command needs approval, or return None."""
    start = 0
    while start < len(words) and (words[start] in SHELL_KEYWORDS or ASSIGNMENT.match(words[start])):
        start += 1
    assignments, words = words[:start], words[start:]
    name = program(words[0]) if words else ""
    if any(OPENROUTER_API.search(word) for word in (words if name in HTTP_CLIENTS else assignments)):
        return "the command calls the OpenRouter API"
    if not words or name in READERS:
        return None
    if name in OPENCODE or re.search(r"[$`].*opencode", words[0]):
        return opencode_reason(words[1:])
    for flag, value in zip(words, words[1:] + [""]):
        if re.match(r"(-m|--model|--provider)[= ]openrouter(/|$)", f"{flag} {value}".rstrip() if "=" not in flag else flag):
            return "the command selects an OpenRouter model"
    if name in SHELLS:
        for flag, script in zip(words[1:], words[2:]):
            if re.fullmatch(r"-\w*c\w*", flag):
                return shell_reason(script)
        return None
    if name == "find":
        executed = [index for index, word in enumerate(words) if word in ("-exec", "-execdir", "-ok", "-okdir")]
        return next(filter(None, (command_reason(words[index + 1:]) for index in executed)), None)
    if name in WRAPPERS or name in PACKAGE_RUNNERS and {"dlx", "exec", "x"} & set(words[1:3]):
        return wrapped_reason(name, words[1:])
    return None


def wrapped_reason(wrapper: str, arguments: list[str]) -> str | None:
    """Find the command inside a wrapper's arguments without knowing the wrapper's own options."""
    if wrapper == "command" and arguments and re.fullmatch(r"-[vV]+", arguments[0]):
        return None
    if wrapper == "eval":
        return shell_reason(" ".join(arguments))
    for index, word in enumerate(arguments):
        if " " in word or "\n" in word:
            if reason := shell_reason(word):
                return reason
        elif program(word) in OPENCODE | SHELLS | WRAPPERS | READERS | HTTP_CLIENTS | {"find"}:
            return command_reason(arguments[index:])
    return None


def opencode_reason(arguments: list[str]) -> str | None:
    """Explain why an OpenCode invocation needs approval, or return None."""
    if arguments and (arguments[0] in OPENCODE_MANAGEMENT or arguments[0] in ("--help", "-h", "--version", "-v")):
        return None
    flags = arguments[:arguments.index("--")] if "--" in arguments else arguments
    if "--help" in flags or "-h" in flags:
        return None
    models = [value for flag, value in zip(flags, flags[1:]) if flag in ("-m", "--model")]
    models += [flag.split("=", 1)[1] for flag in flags if re.match(r"(-m|--model)=", flag)]
    if not models:
        return (
            "this OpenCode call names no model, and OpenCode's default may be an OpenRouter model. "
            "To avoid this question, pass --model with a provider other than openrouter"
        )
    return model_reason(models)


def model_reason(models: list[str]) -> str | None:
    for model in models:
        if model.lower().startswith("openrouter/"):
            return f"the call runs the OpenRouter model {model}"
        if not LITERAL_MODEL.fullmatch(model):
            return f"the provider of model {model!r} cannot be told"
    return None


def selection_reason(selection: dict) -> str | None:
    """Explain why a T3 Code model selection needs approval, or return None."""
    instance = " ".join(str(selection[key]) for key in T3_INSTANCE_KEYS if selection.get(key))
    model = selection.get("model")
    if "openrouter" in f"{instance} {model} {selection.get('options')}".lower():
        return f"the call selects the OpenRouter model {model}"
    if MODEL_CATALOG_INSTANCE.search(instance):
        return model_reason([str(model)]) if model else f"{instance} is selected without a model, and its default may be an OpenRouter model"
    if instance and not model and not SUBSCRIPTION_INSTANCE.search(instance):
        return f"the default model of {instance} cannot be told"
    return None


def model_selections(value: object) -> list[dict]:
    """Collect every model selection in a T3 Code tool input. Prompts and messages are never searched."""
    if isinstance(value, list):
        return [found for item in value for found in model_selections(item)]
    if not isinstance(value, dict):
        return []
    found = []
    for key, item in value.items():
        if key in T3_SELECTION_KEYS and isinstance(item, dict):
            found.append(item)
        else:
            found += model_selections(item)
    return found


def stored_model_reason(id_field: str, identifier: str) -> str | None:
    """Look up the model of an existing T3 Code thread or scheduled task on this machine."""
    import sqlite3  # Loading it for every Bash call would slow the hook down.

    database = Path(os.environ.get("T3CODE_HOME") or Path.home() / ".t3") / "userdata/statev2.sqlite"
    try:
        connection = sqlite3.connect(f"{database.as_uri()}?mode=ro", uri=True, timeout=1)
        try:
            row = connection.execute(T3_STORED_MODEL[id_field], (identifier,)).fetchone()
        finally:
            connection.close()
    except sqlite3.Error as error:
        return f"the model of {identifier} could not be read from T3 Code ({error})"
    if not row or not row[0]:
        return f"the model of {identifier} is not known on this machine"
    return selection_reason(json.loads(row[0]))


def t3_reason(tool: str, arguments: dict) -> str | None:
    """Explain why a T3 Code tool call needs approval, or return None."""
    if tool == "tool_call":
        return t3_reason(str(arguments["name"]), arguments.get("arguments") or {})
    selections = model_selections(arguments)
    for selection in selections:
        if reason := selection_reason(selection):
            return reason
    for script in arguments.get("scripts") or []:
        if reason := shell_reason(script["command"]):
            return reason
    if tool in ("t3_thread_send", "t3_thread_send_attachments") and arguments.get("threadId"):
        return stored_model_reason("threadId", arguments["threadId"])
    if tool == "run_scheduled_task_now":
        return stored_model_reason("taskId", arguments["taskId"])
    if tool == "schedule_task" and arguments.get("scheduledTaskId"):
        return stored_model_reason("taskId", arguments["scheduledTaskId"])
    remote = arguments.get("environmentId") or any(selection.get("environmentId") for selection in selections)
    if remote and tool in ("delegate_task", "schedule_task", "t3_thread_launch") and not any(selection.get("model") for selection in selections):
        return "the call names no model, and the default on the other machine cannot be told"
    return None


def reason_to_ask(call: dict) -> str | None:
    tool, arguments = call["tool_name"], call["tool_input"]
    if tool in ("Bash", "Monitor"):
        # Monitor can also watch a WebSocket, which has no command.
        if tool == "Monitor" and "command" not in arguments:
            return None
        return shell_reason(arguments["command"])
    if match := T3_TOOL.fullmatch(tool):
        return t3_reason(match[1], arguments)
    return None


def main() -> None:
    try:
        reason = reason_to_ask(json.load(sys.stdin))
    except Exception as error:  # Any failure must ask, because a crashed hook lets the call through.
        reason = f"the OpenRouter hook could not read this call ({type(error).__name__}: {error})"
    if reason:
        print(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "ask",
                "permissionDecisionReason": f"OpenRouter sign-off: {reason}. OpenRouter models are billed per token.",
            }
        }))


if __name__ == "__main__":
    main()

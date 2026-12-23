#!/usr/bin/env python3
"""Run the OpenRouter hook with the JSON that Claude Code sends to PreToolUse hooks."""
from __future__ import annotations

import json
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest


HOOK = Path(__file__).resolve().parents[1] / "hooks/openrouter-sign-off.py"
PAID = "openrouter/x-ai/grok-4"
FREE = "opencode/deepseek-v4.1-flash-free"

SHELL_ASKS = [
    f"opencode run --model {PAID} 'fix it'",
    f"opencode run -m={PAID} hi",
    f"cd /srv && FOO=1 /usr/local/bin/opencode run -m {PAID} hi",
    "opencode run 'no model named'",
    "opencode",
    f"opencode run -m {FREE} -m {PAID} hi",
    f"opencode run -- -m {FREE}",
    "opencode run -m \"$MODEL\" hi",
    f"MODEL={PAID}; opencode run -m $MODEL hi",
    # Quoting and expansion
    f"open'code' run -m {PAID}",
    f'"opencode" run -m {PAID}',
    f"\\opencode run -m {PAID}",
    f"open\\\ncode run -m {PAID}",
    f"$'\\x6fpencode' run -m {PAID}",
    f"opencode run -m open\"\"router/x-ai/grok-4 -- hi",
    "OC=opencode; $OC run hi",
    f"$(which opencode) run -m {PAID}",
    f"$RUNNER run -m {PAID}",
    # Nested commands
    f"echo \"$(opencode run -m {PAID} hi)\"",
    f"echo `opencode run -m {PAID} hi`",
    f"diff <(opencode run -m {PAID} hi) out.txt",
    f"(opencode run -m {PAID} hi)",
    f"if true; then opencode run -m {PAID}; fi",
    f"bash -lc 'opencode run -m {PAID} hi'",
    f"bash -c \"sh -c 'opencode run -m {PAID}'\"",
    f"eval 'opencode run' -m {PAID}",
    f"echo 'opencode run -m {PAID}' | sh",
    f"bash <<'EOF'\nopencode run -m {PAID} \"it's\"\nEOF",
    f"cat <<-EOF | bash\n\topencode run -m {PAID}\n\tEOF",
    f"bash <<< 'opencode run -m {PAID}'",
    f"cat <<EOF\n$(opencode run -m {PAID})\nEOF",
    f"cat <<'EOF' > note\nit's text\nEOF\nopencode run -m {PAID}",
    f"# don't stop here\nopencode run -m {PAID}",
    f">out.txt opencode run -m {PAID}",
    # Wrappers
    f"timeout -s KILL 60 opencode run -m {PAID}",
    f"sudo -u vichr env A=1 opencode run -m {PAID}",
    f"cat prompt | xargs -I{{}} opencode run -m {PAID} {{}}",
    f"find . -name '*.md' -exec opencode run -m {PAID} {{}} \\;",
    f"npx -y opencode-ai@latest run -m {PAID}",
    f"mise exec -- opencode run -m {PAID}",
    f"ssh pi 'cd repo && opencode run -m {PAID}'",
    f"tmux new-session -d \"opencode run -m {PAID}\"",
    f"nohup opencode run -m {PAID} hi &>log &",
    # Other clients of the same key
    f"pi --model {PAID} hi",
    f"codex exec -m {PAID} hi",
    "curl https://openrouter.ai/api/v1/chat/completions -d @body.json",
    "ANTHROPIC_BASE_URL=https://openrouter.ai/api claude -p hi",
    "export ANTHROPIC_BASE_URL=https://openrouter.ai/api",
    # Cannot be parsed, and mentions OpenCode
    f"opencode run -m {PAID} 'unclosed",
]

SHELL_PASSES = [
    "ls -la",
    "git status && npm test",
    "echo it's fine",
    f"opencode run --model {FREE} 'compare openrouter/foo'",
    f"timeout 60 opencode run -m {FREE} hi 2>&1 | tail",
    "opencode models openrouter",
    "opencode auth list",
    "opencode --version",
    "command -v opencode && which opencode",
    "rg -n 'openrouter/' src",
    "grep -rn 'opencode run -m openrouter/x' . | head",
    "timeout 5 grep -rn opencode .",
    "xargs -0 grep opencode < files",
    "find . -name opencode",
    "sed -i 's#openrouter/a#openrouter/b#' config.json",
    "cat ~/.config/opencode/opencode.json",
    "git commit -m 'opencode run now asks for openrouter/x' && bash tests/run.sh",
    "git commit -m \"$(cat <<'EOF'\nAsk before `opencode run -m openrouter/x`\n\nIt's billed.\nEOF\n)\"",
    "cat > notes.md <<'EOF'\nDon't run opencode run -m openrouter/x; it costs money.\nEOF",
    "cat > notes.md <<EOF\nUse \\`opencode run\\` with care\nEOF",
    "python3 - <<'EOF'\nprint('opencode run -m openrouter/x')\nEOF",
    "# opencode run -m openrouter/x\nls",
    "curl -s https://openrouter.ai/api/v1/models",
    "curl -s https://openrouter.ai/docs",
]


def t3(tool: str, **arguments: object) -> dict:
    return {"tool_name": f"mcp__t3-code__{tool}", "tool_input": arguments}


PAID_SELECTION = {"instanceId": "opencode", "model": PAID}
SCHEDULE = {"type": "once", "runAt": "2027-01-01T00:00:00Z"}

T3_ASKS = [
    t3("delegate_task", task="x", target={"providerInstanceId": "opencode", "model": PAID}),
    t3("delegate_task", task="x", target={"driverKind": "opencode"}),
    t3("delegate_task", task="x", target={"model": PAID}),
    t3("delegate_task", task="x", target={"environmentId": "other-machine"}),
    t3("create_threads", threads=[{"prompt": "a"}, {"prompt": "b", "target": {"model": PAID}}]),
    t3("t3_thread_launch", title="x", modelSelection=PAID_SELECTION),
    t3("t3_thread_configure", modelSelection=PAID_SELECTION),
    t3("t3_project_update", projectId="p", defaultModelSelection=PAID_SELECTION),
    t3("t3_project_update", projectId="p", scripts=[{"command": f"opencode run -m {PAID}"}]),
    t3("t3_thread_send", threadId="thread:paid", message="go on"),
    t3("t3_thread_send", threadId="thread:unknown", message="go on"),
    t3("run_scheduled_task_now", taskId="task:paid"),
    t3("schedule_task", scheduledTaskId="task:paid", prompt="x"),
    t3("tool_call", name="delegate_task", arguments={"task": "x", "target": {"model": PAID}}),
]

T3_PASSES = [
    t3("delegate_task", task="Read about openrouter/x and opencode run"),
    t3("delegate_task", task="x", target={"providerInstanceId": "opencode", "model": FREE}),
    t3("delegate_task", task="x", target={"providerInstanceId": "codex"}),
    t3("create_threads", threads=[{"prompt": "openrouter", "target": {"model": "claude-opus-5-6"}}]),
    t3("t3_thread_launch", title="openrouter", message="openrouter/x"),
    t3("t3_thread_configure"),
    t3("t3_thread_send", threadId="thread:free", message="openrouter/x"),
    t3("run_scheduled_task_now", taskId="task:free"),
    t3("schedule_task", prompt="openrouter", schedule=SCHEDULE),
    t3("preview_navigate", target={"url": "https://openrouter.ai"}),
]

OTHER_PASSES = [
    {"tool_name": "Edit", "tool_input": {"file_path": "a", "old_string": "a", "new_string": PAID}},
    {"tool_name": "Grep", "tool_input": {"pattern": "openrouter"}},
    {"tool_name": "Monitor", "tool_input": {"ws": {"url": "wss://example.com"}}},
]

MALFORMED = [
    "", "not json", "[]", "null", "{}",
    '{"tool_name":"Bash"}',
    '{"tool_name":"Bash","tool_input":{}}',
    '{"tool_name":"Bash","tool_input":{"command":7}}',
    '{"tool_name":"mcp__t3-code__delegate_task","tool_input":"x"}',
]


class OpenRouterHookTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        home = tempfile.TemporaryDirectory()
        cls.addClassCleanup(home.cleanup)
        cls.t3_home = Path(home.name)
        (cls.t3_home / "userdata").mkdir()
        connection = sqlite3.connect(cls.t3_home / "userdata/statev2.sqlite")
        connection.execute("CREATE TABLE orchestration_v2_projection_threads (thread_id TEXT, payload_json TEXT)")
        connection.execute("CREATE TABLE scheduled_tasks (task_id TEXT, model_selection_json TEXT)")
        for name, selection in {"paid": PAID_SELECTION, "free": {"instanceId": "claudeAgent", "model": "claude-opus-5-6"}}.items():
            connection.execute(
                "INSERT INTO orchestration_v2_projection_threads VALUES (?, ?)",
                (f"thread:{name}", json.dumps({"modelSelection": selection})),
            )
            connection.execute("INSERT INTO scheduled_tasks VALUES (?, ?)", (f"task:{name}", json.dumps(selection)))
        connection.commit()
        connection.close()

    def decision(self, stdin: str) -> str | None:
        """Return the hook's permission decision, or None when it leaves the call alone."""
        result = subprocess.run(
            [HOOK], input=stdin, text=True, capture_output=True, timeout=10,
            env={**os.environ, "T3CODE_HOME": str(self.t3_home)},
        )
        self.assertEqual((result.returncode, result.stderr), (0, ""))
        return json.loads(result.stdout)["hookSpecificOutput"]["permissionDecision"] if result.stdout else None

    def check(self, calls: list[dict], expected: str | None) -> None:
        for call in calls:
            with self.subTest(call=call):
                self.assertEqual(self.decision(json.dumps({"hook_event_name": "PreToolUse", **call})), expected)

    def test_shell_calls_that_may_use_openrouter_ask(self) -> None:
        self.check([{"tool_name": "Bash", "tool_input": {"command": command}} for command in SHELL_ASKS], "ask")
        self.check([{"tool_name": "Monitor", "tool_input": {"command": SHELL_ASKS[0]}}], "ask")

    def test_other_shell_calls_pass(self) -> None:
        self.check([{"tool_name": "Bash", "tool_input": {"command": command}} for command in SHELL_PASSES], None)

    def test_t3_calls_that_may_use_openrouter_ask(self) -> None:
        self.check(T3_ASKS, "ask")

    def test_other_tool_calls_pass(self) -> None:
        self.check(T3_PASSES + OTHER_PASSES, None)

    def test_unreadable_t3_state_asks(self) -> None:
        self.t3_home, original = Path("/nonexistent"), self.t3_home
        self.addCleanup(setattr, self, "t3_home", original)
        self.check([t3("t3_thread_send", threadId="thread:free", message="x")], "ask")

    def test_malformed_input_asks(self) -> None:
        for stdin in MALFORMED:
            with self.subTest(stdin=stdin):
                self.assertEqual(self.decision(stdin), "ask")


if __name__ == "__main__":
    unittest.main()

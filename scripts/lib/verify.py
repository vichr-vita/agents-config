#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tomllib

from skill_metadata import read_skill_frontmatter


REPO = Path(__file__).resolve().parents[2]
CODEX_EXPLICIT_ONLY = "policy:\n  allow_implicit_invocation: false\n"
OPENROUTER_HOOK = "hooks/openrouter-sign-off.py"
OPENROUTER_HOOK_TOOLS = ("Bash", "Monitor", "mcp__t3-code__delegate_task")


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)
    print(f"PASS    {message}")


def frontmatter(skill: Path) -> dict[str, str]:
    label = str(skill.relative_to(REPO)) if skill.is_relative_to(REPO) else str(skill)
    try:
        values = read_skill_frontmatter(skill)
    except ValueError as error:
        raise AssertionError(str(error)) from error
    check(True, f"frontmatter parses {label}")
    check(bool(values.get("name")), f"skill name exists {label}")
    check("description" in values, f"skill description exists {label}")
    return values


def check_codex_metadata(skill: Path, values: dict[str, str]) -> None:
    """Require agents/openai.yaml exactly where it repeats a skill's disable-model-invocation flag for Codex."""
    name = skill.parent.name
    metadata = skill.parent / "agents/openai.yaml"
    if values.get("disable-model-invocation") != "true":
        check(not metadata.exists(), f"no Codex metadata in {name}, which is not user-invoked")
        return
    check(metadata.exists(), f"user-invoked skill has Codex metadata agents/openai.yaml {name}")
    check(metadata.read_text() == CODEX_EXPLICIT_ONLY, f"Codex metadata only turns off implicit invocation in {name}")


def pre_tool_use_hooks(settings: Path) -> list[tuple[str, dict]]:
    """Return the matcher and definition of each PreToolUse hook in the machine-local Claude Code settings."""
    if not settings.exists():
        return []
    entries = json.loads(settings.read_text()).get("hooks", {}).get("PreToolUse", [])
    return [(entry.get("matcher", ""), hook) for entry in entries for hook in entry.get("hooks", [])]


def openrouter_hook_problem(hooks: list[tuple[str, dict]]) -> str | None:
    """Explain why the registered hooks do not enforce the OpenRouter sign-off, or return None."""
    registered = [(matcher, hook) for matcher, hook in hooks if hook.get("command", "").endswith(OPENROUTER_HOOK)]
    if not registered:
        return "is missing"
    unmatched = [
        tool for tool in OPENROUTER_HOOK_TOOLS
        if not any(matcher in ("", "*") or re.fullmatch(matcher, tool) for matcher, _ in registered)
    ]
    if unmatched:
        return f"does not match {', '.join(unmatched)}"
    if any(hook.get("onFailure") != "block" for _, hook in registered):
        return 'lets calls through when it fails, because "onFailure" is not "block"'
    return None


def main() -> int:
    skills: dict[str, Path] = {}
    skill_ids: set[str] = set()
    for skill in sorted((REPO / "skills").glob("*/*/SKILL.md")):
        directory_name = skill.parent.name
        check(directory_name not in skills, f"unique skill directory {directory_name}")
        skills[directory_name] = skill
        values = frontmatter(skill)
        check(values["name"] not in skill_ids, f"unique skill ID {values['name']}")
        skill_ids.add(values["name"])
        check("harnesses" not in values, f"no harness include-list in {directory_name}")
        check_codex_metadata(skill, values)

    reviewer = REPO / "agents/adversarial-reviewer.md"
    reviewer_text = reviewer.read_text()
    check(reviewer_text.startswith("---\n") and "\n---\n\n" in reviewer_text, "reviewer frontmatter parses")
    subprocess.run(["bash", "-n", REPO / "scripts/install.sh"], check=True)
    subprocess.run(["bash", "-n", REPO / "scripts/verify.sh"], check=True)
    check(True, "shell entry points parse")

    user_home = Path.home()
    claude_home = Path(os.environ.get("AGENTS_CONFIG_CLAUDE_HOME", user_home / ".claude")).expanduser()
    codex_home = Path(os.environ.get("AGENTS_CONFIG_CODEX_HOME", user_home / ".codex")).expanduser()
    shared_home = Path(os.environ.get("AGENTS_CONFIG_SHARED_HOME", user_home / ".agents")).expanduser()
    state_home = Path(os.environ.get("AGENTS_CONFIG_STATE_HOME", user_home / ".local/state/agents-config")).expanduser()
    state_file = state_home / "install-state.json"
    if not state_file.exists():
        print(f"SKIP    live installation checks, state missing at {state_file}")
        return 0

    state = json.loads(state_file.read_text())
    check(
        claude_home.joinpath("rules/agents-config.md").read_bytes() == REPO.joinpath("AGENTS.md").read_bytes(),
        "global prompt is installed",
    )
    check(
        codex_home.joinpath("AGENTS.md").read_bytes() == REPO.joinpath("AGENTS.md").read_bytes(),
        "Codex global prompt is installed",
    )
    check(claude_home.joinpath("agents/adversarial-reviewer.md").exists(), "reviewer is installed")
    check(os.access(claude_home / OPENROUTER_HOOK, os.X_OK), "OpenRouter hook is installed and executable")
    codex_reviewer = tomllib.loads(codex_home.joinpath("agents/adversarial-reviewer.toml").read_text())
    check(bool(codex_reviewer.get("developer_instructions", "").strip()), "Codex reviewer is installed")
    for name in skills:
        if name not in state.get("exclusions", []):
            for skills_root in (claude_home / "skills", shared_home / "skills"):
                installed_skill = skills_root / name / "SKILL.md"
                check(installed_skill.exists(), f"skill is installed {installed_skill}")
                frontmatter(installed_skill)
    settings = claude_home / "settings.json"
    hooks = pre_tool_use_hooks(settings)
    if any(hook.get("command") == "rtk hook claude" for _, hook in hooks):
        print("PASS    RTK hook is registered")
    else:
        print(f"WARN    RTK hook is missing from {settings}, run: rtk init -g --auto-patch")
    problem = openrouter_hook_problem(hooks)
    if problem is None:
        print("PASS    OpenRouter hook is registered")
    else:
        print(f"WARN    OpenRouter hook {problem} in {settings}, add the entry from README.md")
    print(f"PASS    live state has {len(state['targets'])} managed target(s)")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, ValueError, json.JSONDecodeError, subprocess.CalledProcessError) as error:
        print(f"FAIL    {error}", file=sys.stderr)
        raise SystemExit(1)

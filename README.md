# Claude Code and Codex configuration

This repository is the editable source for global Claude Code and Codex instructions, skills, and subagents. Installation uses this checkout directly and needs no network access or external skill cache.

Global instructions live in `AGENTS.md`. Skills live under `skills/` in human-readable categories. Categories organize this repository only; installed skill IDs come from each skill's directory name. Upstream skills are checked in with their reference files and licenses, so edit them here to customize them. `skills/provenance.md` records upstream URLs, snapshot commits, and local adaptations.

## Install

Use link mode on a machine where this checkout remains available:

```sh
./scripts/install.sh --link
```

Use copy mode for a self-contained installation:

```sh
./scripts/install.sh --copy
```

Both modes accept repeated `--exclude SKILL` options and `--dry-run`. Copy mode also accepts `--force` when an unmanaged destination should be backed up and replaced.

The installer writes:

- `AGENTS.md` to `~/.claude/rules/agents-config.md`, which leaves `~/.claude/CLAUDE.md` free for local imports.
- `agents/adversarial-reviewer.md` to `~/.claude/agents/`.
- `hooks/openrouter-sign-off.py` to `~/.claude/hooks/`.
- Each skill to `~/.claude/skills/`.
- `AGENTS.md` to `~/.codex/AGENTS.md`.
- The adversarial reviewer, converted to TOML, to `~/.codex/agents/adversarial-reviewer.toml`. It inherits the session's model and sandbox.
- Each skill to `~/.agents/skills/`, where Codex looks for user skills.

It removes any target it previously managed that is no longer in that list. Run `./scripts/verify.sh` after installing and start a new session so Claude Code and Codex pick up the changes. Set the `AGENTS_CONFIG_*` variables documented in `scripts/install.sh` to test against temporary directories.

## RTK

[RTK](https://github.com/rtk-ai/rtk) condenses shell output before it reaches Claude Code. The installer does not set it up because the hook lives in `~/.claude/settings.json`, which stays local to each machine. With the `rtk` binary on `PATH`, run this once per machine:

```sh
rtk init -g --auto-patch
```

The command adds the `PreToolUse` hook to `settings.json`, keeps your existing settings, and backs up the file to `settings.json.bak`. It also writes `~/.claude/RTK.md` and imports it from `~/.claude/CLAUDE.md`. Start a new session afterward. `./scripts/verify.sh` prints a warning when the hook is missing, and `rtk verify` checks the hook and RTK's filters.

The hook leaves `git push --force` and `git reset --hard` unrewritten, so the deny rules below still match them.

## OpenRouter sign-off

OpenRouter models are billed per token, so `hooks/openrouter-sign-off.py` makes Claude Code ask before a call that runs or selects one. It checks shell commands and the T3 Code tools that start work on a model. It also asks when it cannot tell which model a call would use, for example when `opencode run` has no `--model`.

The installer places the script, but Claude Code runs it only once it is registered in `~/.claude/settings.json`. Add this entry to the `hooks.PreToolUse` list, next to the RTK entry, and start a new session:

```json
{
  "matcher": "Bash|Monitor|mcp__t3-code__.*",
  "hooks": [
    {
      "type": "command",
      "command": "~/.claude/hooks/openrouter-sign-off.py",
      "timeout": 10,
      "onFailure": "block"
    }
  ]
}
```

`onFailure` needs Claude Code 2.1.295 or later. It blocks the call when the script is missing, crashes, or times out. Without it, the call would go through. `./scripts/verify.sh` prints a warning when the entry is missing or incomplete.

In link mode the script is a link into this checkout, so switching to a branch without `hooks/`, such as `master`, or reverting the hook should make Claude Code block every Bash, Monitor, and T3 Code call. This is the expected result of `onFailure: block`; it has not been triggered. Remove the entry from `~/.claude/settings.json` with an editor first or, if calls are already blocked, do that or switch the checkout back from a terminal outside Claude Code.

The hook guards against an agent picking a paid model by habit, not against one that works around it. It does not see what a script file, a Python or Node program, or a running OpenCode server does, and it does not read the models set for OpenCode's own agents. Codex and OpenCode do not run Claude Code hooks, so there only the rule in `AGENTS.md` applies. To enforce it, remove the OpenRouter credential from OpenCode or set a spending limit on the key.

## User-invoked skills

A skill with `disable-model-invocation: true` starts only when you name it. Codex ignores that flag, so each of these skills also has an `agents/openai.yaml` that turns off implicit invocation. `./scripts/verify.sh` fails when a skill has one without the other.

## Checks

`tests/test-skill-metadata.py` and `tests/test-installer.sh` run in CI on pull requests and on pushes to `master`. The installer test also runs `tests/test-openrouter-hook.py`. Run them locally with the same commands.

## Managed and local files

The repository does not manage credentials, sessions, caches, `~/.claude/settings.json`, or `~/.codex/config.toml`. Keep machine-specific imports in `~/.claude/CLAUDE.md`.

Instructions are requests, not enforcement. These deny rules back the force-push and hard-reset rules in `~/.claude/settings.json`, and they hold in every permission mode:

```json
{
  "permissions": {
    "deny": [
      "Bash(git push --force*)",
      "Bash(git push -f*)",
      "Bash(git push * --force*)",
      "Bash(git push * -f*)",
      "Bash(git reset --hard*)",
      "Bash(git -C * push --force*)",
      "Bash(git -C * push -f*)",
      "Bash(git -C * push * --force*)",
      "Bash(git -C * push * -f*)",
      "Bash(git -C * reset --hard*)"
    ]
  }
}
```

A denied command needs you to run it yourself.

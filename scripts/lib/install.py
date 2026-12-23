#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone


REPO = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Artifact:
    target: Path
    source: Path
    source_id: str
    revision: str


def run(*args: str, cwd: Path | None = None, capture: bool = False) -> str:
    result = subprocess.run(
        args,
        cwd=cwd,
        check=True,
        text=True,
        stdout=subprocess.PIPE if capture else None,
    )
    return result.stdout.strip() if capture else ""


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    if path.is_file():
        hasher.update(path.read_bytes())
        return hasher.hexdigest()
    for item in sorted(p for p in path.rglob("*") if p.is_file()):
        hasher.update(item.relative_to(path).as_posix().encode())
        hasher.update(b"\0")
        hasher.update(item.read_bytes())
        hasher.update(b"\0")
    return hasher.hexdigest()


def remove_path(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.exists():
        shutil.rmtree(path)


def copy_path(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=f".{target.name}.", dir=target.parent)) / "value"
    if source.is_dir():
        shutil.copytree(source, staging, symlinks=True)
    else:
        shutil.copy2(source, staging)
    remove_path(target)
    staging.replace(target)
    staging.parent.rmdir()


def matching(target: Path, source: Path, mode: str) -> bool:
    if mode == "link":
        return target.is_symlink() and target.resolve(strict=False) == source.resolve()
    if not os.path.lexists(target):
        return False
    if target.is_symlink() or target.is_dir() != source.is_dir():
        return False
    return digest(target) == digest(source)


def render_codex_agent(source: Path) -> str:
    """Convert a Claude Code subagent file into a Codex custom agent TOML file."""
    text = source.read_text()
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        raise RuntimeError(f"subagent frontmatter does not parse: {source}")
    header, body = text[4:].split("\n---\n", 1)
    fields = dict(line.split(": ", 1) for line in header.splitlines() if ": " in line)
    if "'''" in body:
        raise RuntimeError(f"subagent body cannot be embedded in a TOML literal string: {source}")
    return (
        f"name = {json.dumps(fields['name'])}\n"
        f"description = {json.dumps(fields['description'])}\n"
        f"model_reasoning_effort = {json.dumps(fields.get('effort', 'medium'))}\n\n"
        f"developer_instructions = '''\n{body.strip()}\n'''\n"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Install the Claude Code and Codex configuration.")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--link", action="store_const", const="link", dest="mode")
    mode.add_argument("--copy", action="store_const", const="copy", dest="mode")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--exclude", action="append", default=[], metavar="SKILL")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.force and args.mode != "copy":
        parser.error("--force is supported only with --copy")
    return args


def require_writable(path: Path, label: str) -> None:
    probe = path
    while not probe.exists():
        if probe.parent == probe:
            raise RuntimeError(f"cannot resolve a writable parent for {label}: {path}")
        probe = probe.parent
    if not os.access(probe, os.W_OK | os.X_OK):
        raise RuntimeError(f"{label} is not writable: {probe}")


def main() -> int:
    args = parse_args()
    user_home = Path.home()
    claude_home = Path(os.environ.get("AGENTS_CONFIG_CLAUDE_HOME", user_home / ".claude")).expanduser()
    codex_home = Path(os.environ.get("AGENTS_CONFIG_CODEX_HOME", user_home / ".codex")).expanduser()
    shared_home = Path(os.environ.get("AGENTS_CONFIG_SHARED_HOME", user_home / ".agents")).expanduser()
    state_home = Path(os.environ.get("AGENTS_CONFIG_STATE_HOME", user_home / ".local/state/agents-config")).expanduser()
    backup_home = Path(os.environ.get("AGENTS_CONFIG_BACKUP_HOME", user_home / ".agents-config-backups")).expanduser()
    state_file = state_home / "install-state.json"
    require_writable(claude_home, "Claude Code home")
    require_writable(codex_home, "Codex home")
    require_writable(shared_home, "shared agent home")
    require_writable(state_home, "installer state home")
    require_writable(backup_home, "backup home")
    exclusions = set(args.exclude)

    skills: dict[str, Path] = {}
    for skill_file in sorted((REPO / "skills").glob("*/*/SKILL.md")):
        name = skill_file.parent.name
        if name in skills:
            raise RuntimeError(f"duplicate skill directory: {name}")
        skills[name] = skill_file.parent

    unknown_exclusions = exclusions - set(skills)
    if unknown_exclusions:
        raise RuntimeError(f"unknown excluded skill: {', '.join(sorted(unknown_exclusions))}")

    revision = run("git", "rev-parse", "HEAD", cwd=REPO, capture=True)
    artifacts: list[Artifact] = [
        Artifact(claude_home / "rules/agents-config.md", REPO / "AGENTS.md", "global-prompt", revision),
        Artifact(claude_home / "agents/adversarial-reviewer.md", REPO / "agents/adversarial-reviewer.md", "adversarial-reviewer", revision),
        Artifact(claude_home / "hooks/openrouter-sign-off.py", REPO / "hooks/openrouter-sign-off.py", "openrouter-hook", revision),
        Artifact(codex_home / "AGENTS.md", REPO / "AGENTS.md", "global-prompt", revision),
    ]

    # Codex reads TOML agents, so link mode points at a rendered copy in the state directory.
    rendered_reviewer = state_home / "rendered/codex/adversarial-reviewer.toml"
    reviewer_toml = render_codex_agent(REPO / "agents/adversarial-reviewer.md")
    if not args.dry_run:
        rendered_reviewer.parent.mkdir(parents=True, exist_ok=True)
        rendered_reviewer.write_text(reviewer_toml)
    artifacts.append(Artifact(codex_home / "agents/adversarial-reviewer.toml", rendered_reviewer, "adversarial-reviewer", revision))

    for name, source in skills.items():
        if name not in exclusions:
            artifacts.append(Artifact(claude_home / "skills" / name, source, f"skill:{name}", revision))
            artifacts.append(Artifact(shared_home / "skills" / name, source, f"skill:{name}", revision))

    previous = {entry["target"]: entry for entry in json.loads(state_file.read_text()).get("targets", [])} if state_file.exists() else {}
    desired_targets = {str(item.target) for item in artifacts}
    changes = 0
    backup_dir: Path | None = None

    for old_target in sorted(set(previous) - desired_targets):
        target = Path(old_target)
        if os.path.lexists(target):
            print(f"REMOVE  {target}")
            changes += 1
            if not args.dry_run:
                remove_path(target)

    state_targets = []
    for item in artifacts:
        if not item.source.exists():
            if args.dry_run:
                continue
            raise RuntimeError(f"missing installation source: {item.source}")
        item_hash = digest(item.source)
        state_targets.append(
            {
                "target": str(item.target),
                "source": item.source_id,
                "revision": item.revision,
                "mode": args.mode,
                "sha256": item_hash,
            }
        )
        if matching(item.target, item.source, args.mode):
            print(f"OK      {item.target}")
            continue
        managed = str(item.target) in previous
        if os.path.lexists(item.target) and not managed and not args.force:
            raise RuntimeError(f"unmanaged destination exists, use --copy --force to back it up: {item.target}")
        print(f"UPDATE  {item.target}" if os.path.lexists(item.target) else f"INSTALL {item.target}")
        changes += 1
        if args.dry_run:
            continue
        if os.path.lexists(item.target) and not managed:
            if backup_dir is None:
                stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
                backup_dir = backup_home / stamp / "unmanaged-collisions"
            backup_target = backup_dir / str(item.target).lstrip("/")
            backup_target.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(item.target, backup_target)
            print(f"BACKUP  {backup_target}")
        if args.mode == "link":
            remove_path(item.target)
            item.target.parent.mkdir(parents=True, exist_ok=True)
            item.target.symlink_to(item.source)
        else:
            copy_path(item.source, item.target)

    if args.dry_run:
        print(f"DRY RUN {changes} filesystem change(s)")
        return 0

    state_home.mkdir(parents=True, exist_ok=True)
    state = {
        "schema": 1,
        "repository": str(REPO),
        "repository_revision": revision,
        "mode": args.mode,
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "exclusions": sorted(exclusions),
        "targets": sorted(state_targets, key=lambda entry: entry["target"]),
    }
    state_file.write_text(json.dumps(state, indent=2) + "\n")
    print(f"DONE    {changes} filesystem change(s)")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, ValueError, OSError, subprocess.CalledProcessError) as error:
        print(f"ERROR   {error}", file=sys.stderr)
        raise SystemExit(1)

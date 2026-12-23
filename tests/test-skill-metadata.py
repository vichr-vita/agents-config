#!/usr/bin/env python3
import json
from pathlib import Path
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts/lib"))

from skill_metadata import read_skill_frontmatter
from verify import check_codex_metadata, openrouter_hook_problem


# Skills with side effects or a mode switch. The agent must not start these on its own.
USER_INVOKED = {
    "configure-agents",
    "ponytail-review",
    "setup-github-project",
    "ui-implement",
    "ui-init",
    "understand",
    "ux-details",
}


class FrontmatterTest(unittest.TestCase):
    def write_skill(self, body: str) -> Path:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        skill = Path(directory.name) / "SKILL.md"
        skill.write_text(body)
        return skill

    def test_reads_top_level_keys_and_unquotes(self) -> None:
        skill = self.write_skill('---\nname: "example"\ndescription: Example.\n---\nBody\n')
        self.assertEqual(read_skill_frontmatter(skill), {"name": "example", "description": "Example."})

    def test_rejects_duplicate_keys(self) -> None:
        with self.assertRaisesRegex(ValueError, "duplicate"):
            read_skill_frontmatter(self.write_skill("---\nname: a\nname: b\n---\n"))

    def test_rejects_unclosed_frontmatter(self) -> None:
        with self.assertRaisesRegex(ValueError, "does not close"):
            read_skill_frontmatter(self.write_skill("---\nname: a\n"))


class SkillInvocationTest(unittest.TestCase):
    def test_user_invoked_skills_set_the_flag(self) -> None:
        skills = {skill.parent.name: skill for skill in (REPO / "skills").glob("*/*/SKILL.md")}
        for name in sorted(USER_INVOKED):
            with self.subTest(skill=name):
                self.assertEqual(read_skill_frontmatter(skills[name]).get("disable-model-invocation"), "true")


class CodexMetadataTest(unittest.TestCase):
    def check_skill(self, values: dict[str, str], metadata: str | None) -> None:
        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / "example/SKILL.md"
            openai = skill.parent / "agents/openai.yaml"
            openai.parent.mkdir(parents=True)
            if metadata is not None:
                openai.write_text(metadata)
            check_codex_metadata(skill, values)

    def test_accepts_explicit_only_policy(self) -> None:
        self.check_skill({"disable-model-invocation": "true"}, "policy:\n  allow_implicit_invocation: false\n")

    def test_rejects_user_invoked_skill_without_metadata(self) -> None:
        with self.assertRaisesRegex(AssertionError, "has Codex metadata"):
            self.check_skill({"disable-model-invocation": "true"}, None)

    def test_rejects_skill_without_the_flag(self) -> None:
        with self.assertRaisesRegex(AssertionError, "user-invoked"):
            self.check_skill({}, "policy:\n  allow_implicit_invocation: false\n")

    def test_rejects_policy_that_allows_implicit_invocation(self) -> None:
        with self.assertRaisesRegex(AssertionError, "implicit invocation"):
            self.check_skill({"disable-model-invocation": "true"}, "policy:\n  allow_implicit_invocation: true\n")


class OpenRouterHookRegistrationTest(unittest.TestCase):
    HOOK = {"type": "command", "command": "~/.claude/hooks/openrouter-sign-off.py", "onFailure": "block"}

    def test_accepts_the_readme_entry(self) -> None:
        readme = (REPO / "README.md").read_text()
        section = readme.split("## OpenRouter sign-off", 1)[1]
        entry = json.loads(section.split("```json\n", 1)[1].split("```", 1)[0])
        self.assertIsNone(openrouter_hook_problem([(entry["matcher"], hook) for hook in entry["hooks"]]))

    def test_reports_incomplete_registration(self) -> None:
        cases = {
            "is missing": [("Bash", {"command": "rtk hook claude"})],
            "does not match Monitor, mcp__t3-code__delegate_task": [("Bash", self.HOOK)],
            "onFailure": [("*", {**self.HOOK, "onFailure": "continue"})],
        }
        for problem, hooks in cases.items():
            with self.subTest(problem=problem):
                self.assertIn(problem, openrouter_hook_problem(hooks))


if __name__ == "__main__":
    unittest.main()

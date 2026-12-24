"""Tests for the playbook checker: each kind of problem is planted once and must be reported.

Run: python -m unittest discover -s scripts
"""
import tempfile
import unittest
from pathlib import Path

from check_playbook import anchors, check

REQUIRED = {"01-delivery/brief.md": ["Problem", "Scoring"]}
GOOD = {
    "README.md": "# Playbook\n[brief](01-delivery/brief.md) [example](examples/x/brief.md)\n",
    "01-delivery/brief.md": "# Brief\n## Problem\n## Scoring\n",
    "examples/x/brief.md": "# Brief: X\n> Example of [brief](../../01-delivery/brief.md).\n\n## Problem\n",
}


class CheckPlaybook(unittest.TestCase):
    def problems(self, **changes: str) -> list[str]:
        files = GOOD | {k.replace("__", "/") + ".md": v for k, v in changes.items()}
        with tempfile.TemporaryDirectory() as tmp:
            for rel, text in files.items():
                path = Path(tmp, rel)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
            return check(Path(tmp), REQUIRED)

    def assertOne(self, problems: list[str], expected: str) -> None:
        self.assertEqual(len(problems), 1, problems)
        self.assertIn(expected, problems[0])

    def test_good_playbook_has_no_problems(self):
        # The example has no "Scoring" section: guidance is not repeated in examples.
        self.assertEqual(self.problems(), [])

    def test_example_missing_a_template_section(self):
        text = GOOD["examples/x/brief.md"].replace("## Problem", "## Other")
        self.assertOne(self.problems(examples__x__brief=text), "missing section 'Problem'")

    def test_example_without_template_link(self):
        self.assertOne(self.problems(examples__x__brief="# X\n## Problem\n"), "link to its template")

    def test_template_missing_a_section(self):
        files = {"01-delivery__brief": "# Brief\n## Scoring\n"}
        self.assertOne(self.problems(**files), "missing section 'Problem'")

    def test_unlisted_example(self):
        self.assertOne(self.problems(README="[brief](01-delivery/brief.md)"), "example not listed")

    def test_unregistered_template(self):
        self.assertOne(self.problems(**{"01-delivery__new": "# New\n"}), "no required sections")

    def test_broken_file_and_anchor_links(self):
        self.assertOne(self.problems(README=GOOD["README.md"] + "[a](gone.md)"), "gone.md")
        self.assertOne(self.problems(README=GOOD["README.md"] + "[a](01-delivery/brief.md#nope)"), "#nope")
        self.assertEqual(self.problems(README=GOOD["README.md"] + "[a](01-delivery/brief.md#problem)"), [])

    def test_links_and_headings_in_code_are_ignored(self):
        self.assertEqual(self.problems(README=GOOD["README.md"] + "`[a](x.md)`\n```\n[b](y.md)\n```\n"), [])

    def test_github_style_anchors(self):
        self.assertEqual(anchors("## Days 1–30: understand\n## A\n## A\n"), {"days-130-understand", "a", "a-1"})


if __name__ == "__main__":
    unittest.main()

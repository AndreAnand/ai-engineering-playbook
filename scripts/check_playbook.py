"""Checks the playbook: required sections in each template, and every internal link resolves.

Run: python scripts/check_playbook.py   (no dependencies, exits 1 on any problem)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED = {
    "01-delivery/engagement-brief.md": ["Problem", "Measure of success", "Users and decisions", "Risks", "Sign-off"],
    "01-delivery/risk-register.md": ["Scoring", "Register"],
    "01-delivery/adr-template.md": ["Context", "Options", "Decision", "Consequences"],
    "02-quality/eval-policy.md": ["Gates", "Tracked, not gated", "Test data rules"],
    "02-quality/model-rollout-checklist.md": ["Before", "During", "After"],
    "02-quality/game-day.md": ["Choosing the fault", "Hypothesis", "Method", "Checks", "Safety", "Report"],
    "03-safety/connector-security-review.md": ["The lethal trifecta check", "Review", "Trifecta verdict"],
    "03-safety/ai-incident-postmortem.md": ["Summary", "How it was found", "Root cause", "Actions", "Lessons"],
    "04-team/operating-model.md": ["Roles", "Who decides what", "Rituals"],
    "04-team/hiring-rubric-ai-engineer.md": ["Red flags"],
    "04-team/interview-loop.md": ["After the loop"],
    "04-team/onboarding-30-60-90.md": ["Days 1–30: understand", "Days 31–60: contribute", "Days 61–90: own"],
    "05-metrics/ai-delivery-metrics.md": ["Report format"],
}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def headings(text: str) -> set[str]:
    return {m.group(1).strip() for m in re.finditer(r"^#{1,6}\s+(.+)$", text, re.M)}


def main() -> int:
    problems = []
    for rel, sections in REQUIRED.items():
        path = ROOT / rel
        if not path.exists():
            problems.append(f"missing template: {rel}")
            continue
        found = headings(path.read_text(encoding="utf-8"))
        problems += [f"{rel}: missing section '{s}'" for s in sections if not any(h.startswith(s) for h in found)]

    for md in sorted(ROOT.rglob("*.md")):
        for target in LINK.findall(md.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if not (md.parent / target.split("#")[0]).resolve().exists():
                problems.append(f"{md.relative_to(ROOT)}: broken link -> {target}")

    for p in problems:
        print("✗", p)
    print(f"{len(REQUIRED)} templates checked, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

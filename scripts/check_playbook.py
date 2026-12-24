"""Checks the playbook: required sections in templates and filled examples, the README index, and internal links.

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
    "01-delivery/runbook-template.md": ["At a glance", "Is it healthy?", "Failure modes", "Stop and switch back",
                                        "Known limits", "Last tested"],
    "01-delivery/handover-checklist.md": ["Owners", "What changes hands", "Shadow period", "Exit criterion", "Sign-off"],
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
# Sections that explain how to use a template. A filled example doesn't repeat them.
GUIDANCE = {"Scoring", "The lethal trifecta check", "Report format"}

FENCE = re.compile(r"^(```|~~~).*?^\1[^\n]*$", re.M | re.S)
INLINE_CODE = re.compile(r"`[^`\n]*`")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.+)$", re.M)


def headings(text: str) -> list[str]:
    return [h.strip() for h in HEADING.findall(FENCE.sub("", text))]


def links(text: str) -> list[str]:
    return LINK.findall(INLINE_CODE.sub("", FENCE.sub("", text)))


def anchors(text: str) -> set[str]:
    """Heading anchors as GitHub builds them: lower case, punctuation dropped, spaces to hyphens."""
    seen: dict[str, int] = {}
    result = set()
    for h in headings(text):
        h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h)
        slug = re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-")
        n = seen.get(slug, 0)
        seen[slug] = n + 1
        result.add(f"{slug}-{n}" if n else slug)
    return result


def missing(text: str, sections: list[str]) -> list[str]:
    found = headings(text)
    return [s for s in sections if not any(h.startswith(s) for h in found)]


def check(root: Path, required: dict[str, list[str]]) -> list[str]:
    problems = []
    readme = root / "README.md"
    indexed = {(root / t.split("#")[0]).resolve() for t in links(readme.read_text(encoding="utf-8"))}

    for rel, sections in required.items():
        path = root / rel
        if not path.exists():
            problems.append(f"missing template: {rel}")
            continue
        problems += [f"{rel}: missing section '{s}'" for s in missing(path.read_text(encoding="utf-8"), sections)]
        if path.resolve() not in indexed:
            problems.append(f"README.md: template not listed: {rel}")

    for path in sorted(root.glob("[0-9][0-9]-*/*.md")):
        if path.relative_to(root).as_posix() not in required:
            problems.append(f"{path.relative_to(root).as_posix()}: no required sections defined in check_playbook.py")

    # A filled example names its template in the first link of the quote under its title.
    for path in sorted(root.glob("examples/**/*.md")):
        rel, text = path.relative_to(root).as_posix(), path.read_text(encoding="utf-8")
        intro = "\n".join(line for line in text.splitlines() if line.startswith(">"))
        target = next(iter(links(intro)), "")
        template = (path.parent / target.split("#")[0]).resolve()
        name = next((r for r in required if (root / r).resolve() == template), None)
        if name is None:
            problems.append(f"{rel}: the intro quote doesn't link to its template first")
            continue
        wanted = [s for s in required[name] if s not in GUIDANCE]
        problems += [f"{rel}: missing section '{s}' from {name}" for s in missing(text, wanted)]
        if path.resolve() not in indexed:
            problems.append(f"README.md: example not listed: {rel}")

    for md in sorted(root.rglob("*.md")):
        for target in links(md.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            file, _, anchor = target.partition("#")
            dest = (md.parent / file).resolve() if file else md
            broken = not dest.exists() or (
                anchor and dest.suffix == ".md" and anchor not in anchors(dest.read_text(encoding="utf-8")))
            if broken:
                problems.append(f"{md.relative_to(root).as_posix()}: broken link -> {target}")
    return problems


def main() -> int:
    problems = check(ROOT, REQUIRED)
    for p in problems:
        print("✗", p)
    print(f"{len(REQUIRED)} templates checked, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

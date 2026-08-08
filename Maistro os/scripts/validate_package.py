#!/usr/bin/env python3
"""Validate the portable mAIstro OS structure and canonical skills."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    "AGENTS.md", "CLAUDE.md", "START-HERE.md", "PRIVACY.md", ".env.example",
    ".gitignore", ".agents/skills", ".claude/skills",
    "projects", "scripts/privacy_scan.py", "system/context", "system/modules",
    "system/plans", "system/outputs", "system/reference",
]
REQUIRED_SKILLS = {
    "business-audit", "creative-control", "diagram", "explore", "focus",
    "humanize-writing", "implement-plan", "implementation-plan", "install-module",
    "invoice-draft", "juggle", "karajan", "linkedin", "lockin", "mcp-integration",
    "prime", "safe-share", "setup", "skill-creator", "slides", "superdesign",
    "task-audit", "today", "where-we-at", "youtube",
}


def parse_frontmatter(path: Path) -> tuple[set[str], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return set(), "missing YAML frontmatter"
    end = text.find("\n---\n", 4)
    if end < 0:
        return set(), "unclosed YAML frontmatter"
    keys = set()
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            keys.add(line.split(":", 1)[0].strip())
    return keys, ""


def main() -> int:
    errors: list[str] = []

    for relative in REQUIRED:
        if not (ROOT / relative).exists():
            errors.append(f"missing required path: {relative}")
    if (ROOT / ".env").exists():
        errors.append("unsafe credential file present: .env")
    if (ROOT / ".claude" / "commands").exists():
        errors.append("legacy command folder present: .claude/commands")

    canonical = ROOT / ".agents" / "skills"
    compatibility = ROOT / ".claude" / "skills"
    canonical_names = sorted(p.name for p in canonical.iterdir() if p.is_dir()) if canonical.exists() else []
    compatibility_names = sorted(p.name for p in compatibility.iterdir() if p.is_dir()) if compatibility.exists() else []
    if set(canonical_names) != REQUIRED_SKILLS:
        missing = sorted(REQUIRED_SKILLS - set(canonical_names))
        unexpected = sorted(set(canonical_names) - REQUIRED_SKILLS)
        if missing:
            errors.append(f"missing native skills: {', '.join(missing)}")
        if unexpected:
            errors.append(f"unexpected native skills: {', '.join(unexpected)}")
    if canonical_names != compatibility_names:
        errors.append("canonical and Claude compatibility skill lists differ; run scripts/sync_skills.py")

    canonical_files = {
        path.relative_to(canonical) for path in canonical.rglob("*") if path.is_file()
    } if canonical.exists() else set()
    compatibility_files = {
        path.relative_to(compatibility) for path in compatibility.rglob("*") if path.is_file()
    } if compatibility.exists() else set()
    if canonical_files != compatibility_files:
        errors.append("canonical and Claude compatibility skill files differ; run scripts/sync_skills.py")
    else:
        for relative in sorted(canonical_files):
            if (canonical / relative).read_bytes() != (compatibility / relative).read_bytes():
                errors.append(f"Claude compatibility skill is stale: {relative}")
                break

    name_pattern = re.compile(r"^[a-z0-9-]{1,64}$")
    for skill_name in canonical_names:
        skill_dir = canonical / skill_name
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.exists():
            errors.append(f"skill missing SKILL.md: {skill_name}")
            continue
        if not name_pattern.fullmatch(skill_name):
            errors.append(f"invalid skill folder name: {skill_name}")
        keys, issue = parse_frontmatter(skill_file)
        if issue:
            errors.append(f"{skill_name}: {issue}")
        elif keys != {"name", "description"}:
            errors.append(f"{skill_name}: frontmatter must contain only name and description")

    scan = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "privacy_scan.py"), str(ROOT)],
        text=True,
        capture_output=True,
    )
    if scan.returncode:
        errors.append(scan.stdout.strip() or scan.stderr.strip() or "privacy scan failed")

    if errors:
        print(f"Package validation failed with {len(errors)} issue(s):")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Package validation passed: {len(canonical_names)} skills and {len(REQUIRED)} required paths checked")
    print(scan.stdout.strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())

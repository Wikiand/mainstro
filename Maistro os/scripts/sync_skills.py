#!/usr/bin/env python3
"""Synchronize canonical .agents/skills into .claude/skills."""

from __future__ import annotations

import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / ".agents" / "skills"
DESTINATION = ROOT / ".claude" / "skills"


def main() -> None:
    if not SOURCE.exists():
        raise SystemExit(f"Canonical skill folder not found: {SOURCE}")
    if DESTINATION.exists():
        shutil.rmtree(DESTINATION)
    shutil.copytree(SOURCE, DESTINATION)
    count = len([path for path in SOURCE.iterdir() if path.is_dir()])
    print(f"Synchronized {count} skill(s) into {DESTINATION}")


if __name__ == "__main__":
    main()

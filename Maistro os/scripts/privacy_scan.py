#!/usr/bin/env python3
"""Scan a folder for common secrets, identifiers, and unsafe share artifacts."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path


SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__", "dist", "build"}
TEXT_EXTENSIONS = {
    ".md", ".txt", ".json", ".jsonl", ".yaml", ".yml", ".toml", ".ini",
    ".cfg", ".conf", ".csv", ".tsv", ".py", ".js", ".ts", ".tsx", ".jsx",
    ".sh", ".zsh", ".bash", ".html", ".css", ".xml", ".sql", ".env",
}
UNSAFE_NAMES = {
    ".env", ".DS_Store", "Thumbs.db", "credentials.json", "service-account.json",
}
UNSAFE_SUFFIXES = {".pem", ".p12", ".pfx", ".key", ".sqlite", ".sqlite3", ".db"}

PATTERNS = [
    ("private key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("OpenAI-style secret", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b")),
    ("Anthropic-style secret", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("Stripe live secret", re.compile(r"\bsk_live_[A-Za-z0-9]{16,}\b")),
    ("GitHub token", re.compile(r"\bgh(?:p|o|u|s|r)_[A-Za-z0-9]{24,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{16,}\b")),
    ("AWS access key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("absolute macOS home path", re.compile(r"/" + r"Users/[^/\s]+/")),
    ("absolute Windows home path", re.compile(r"[A-Za-z]:\\" + r"Users\\[^\\\s]+\\")),
    ("email address", re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)),
]

PLACEHOLDER_MARKERS = (
    "example.com", "example.org", "example.net", "your_", "your-", "placeholder",
    "changeme", "replace_me", "replace-me", "<token>", "<key>", "[email]",
)


def is_probably_text(path: Path) -> bool:
    if path.name in {".env", ".env.example"}:
        return True
    if path.suffix.lower() in TEXT_EXTENSIONS:
        return True
    try:
        chunk = path.read_bytes()[:2048]
    except OSError:
        return False
    return b"\0" not in chunk


def iter_files(root: Path):
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            yield Path(current) / name


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default=".", help="Folder or file to scan")
    parser.add_argument(
        "--term", action="append", default=[],
        help="Additional case-insensitive term to flag; may be repeated",
    )
    args = parser.parse_args()

    target = Path(args.path).expanduser().resolve()
    if not target.exists():
        print(f"Privacy scan could not find: {target}")
        return 2

    files = [target] if target.is_file() else list(iter_files(target))
    findings: list[str] = []

    for path in files:
        rel = path.name if target.is_file() else str(path.relative_to(target))
        lower_name = path.name.lower()
        if path.name in UNSAFE_NAMES or path.suffix.lower() in UNSAFE_SUFFIXES:
            findings.append(f"unsafe file: {rel}")
        if lower_name.startswith(".env.") and lower_name != ".env.example":
            findings.append(f"environment file: {rel}")
        if not is_probably_text(path):
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            findings.append(f"unreadable file: {rel}")
            continue

        for line_number, line in enumerate(text.splitlines(), start=1):
            lower_line = line.lower()
            if any(marker in lower_line for marker in PLACEHOLDER_MARKERS):
                placeholder_line = True
            else:
                placeholder_line = False

            for label, pattern in PATTERNS:
                if pattern.search(line) and not placeholder_line:
                    findings.append(f"{label}: {rel}:{line_number}")
            for term in args.term:
                if term and term.casefold() in line.casefold():
                    findings.append(f"custom term '{term}': {rel}:{line_number}")

    unique = sorted(set(findings))
    if unique:
        print(f"Privacy scan found {len(unique)} item(s) to review:")
        for finding in unique:
            print(f"- {finding}")
        return 1

    print(f"Privacy scan passed: {len(files)} file(s) checked in {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

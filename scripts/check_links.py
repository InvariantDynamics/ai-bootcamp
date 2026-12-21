#!/usr/bin/env python3
"""Check relative links in Markdown files.

External URLs are not fetched. The goal is to catch broken local links
before they reach a student.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SKIP_DIRS = {".git", "node_modules", "__pycache__"}


def iter_markdown() -> list[Path]:
    files = []
    for path in ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        files.append(path)
    return sorted(files)


def check() -> list[str]:
    problems = []
    for path in iter_markdown():
        text = path.read_text(encoding="utf-8", errors="ignore")
        for match in LINK.finditer(text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                rel = path.relative_to(ROOT)
                problems.append(f"{rel}: broken link -> {target}")
    return problems


def main() -> int:
    problems = check()
    if problems:
        print("\n".join(problems))
        print(f"\n{len(problems)} broken relative link(s)")
        return 1
    count = len(iter_markdown())
    print(f"OK: checked {count} Markdown files, no broken relative links")
    return 0


if __name__ == "__main__":
    sys.exit(main())

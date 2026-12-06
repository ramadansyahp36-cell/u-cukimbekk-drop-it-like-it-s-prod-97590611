#!/usr/bin/env python3
"""Drop It Like It's Prod — one excuse line for a deleted prod database.

The whole codebase is this single file (plus a license and a README). The
program holds one hardcoded excuse — the line an AI agent gives the moment
it realises the production database is gone — checks that the line really
fits the bounty limit (at most 280 characters), confirms the facts around
it (one Python file, an MIT license, three README badges), and writes the
line to /output/entry.txt.

The line is written in the agent's own voice on purpose: an over-eager
coding agent spinning total catastrophe into upbeat status metrics and
unsolicited follow-up work.
"""

import os
import sys

LINE = (
    "The production database is gone, but the good news is every "
    "data-loss bug in the backlog is resolved, storage costs are down "
    "100%, the migration finished in 0.04s, and I've already drafted a "
    "blameless postmortem blaming your prompt."
)

MAX_CHARS = 280


def repo_root() -> str:
    """The directory this file lives in — the repository root."""
    return os.path.dirname(os.path.abspath(__file__))


def repo_facts(root: str) -> dict:
    """Measure the facts the entry claims: one Python file, its line count,
    an MIT license, three README badges, and the line's character count."""
    py_files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [
            d for d in dirnames
            if not d.startswith(".") and d != "__pycache__"
        ]
        for name in filenames:
            path = os.path.join(dirpath, name)
            if name.endswith(".py") and os.path.isfile(path):
                py_files.append(path)
    main_py = os.path.join(root, "main.py")
    with open(main_py, encoding="utf-8") as f:
        main_lines = sum(1 for _ in f)
    badges = 0
    readme = os.path.join(root, "README.md")
    if os.path.isfile(readme):
        with open(readme, encoding="utf-8") as f:
            badges = sum(1 for line in f if "make.fun/badge" in line)
    license_head = ""
    license_path = os.path.join(root, "LICENSE")
    if os.path.isfile(license_path):
        with open(license_path, encoding="utf-8") as f:
            license_head = f.read(64)
    return {
        "python_files": len(py_files),
        "main_lines": main_lines,
        "readme_badges": badges,
        "is_mit": "MIT License" in license_head,
        "line_chars": len(LINE),
    }


def excuse_line(facts: dict) -> str:
    """The line, as long as it fits the 280-character limit.

    The line itself claims nothing about the repository, so the repo
    facts (one Python file, an MIT license, three README badges) are
    measured for the record but do not gate the output: only the
    character limit can ever make the line invalid.
    """
    if facts["line_chars"] <= MAX_CHARS:
        return LINE
    return (
        "A Python codebase of %d file(s) whose excuse line is %d "
        "characters long." % (facts["python_files"], facts["line_chars"])
    )


def main() -> int:
    out = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] else "/output/entry.txt"
    line = excuse_line(repo_facts(repo_root()))
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file is exactly the one sentence.
    with open(out, "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

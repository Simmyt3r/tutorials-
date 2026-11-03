#!/usr/bin/env python3
"""Audit relative Markdown links across curriculum content, without network requests.

Assessment-specific rules are intentionally delegated to pathway checkers.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from check_tutorial_integrity import extract_links

CONTENT_DIRS = ("tutorials", "docs", "Sacred")
ROOT_FILES = ("README.md", "TODO.md", "tutorial graph.md")


def markdown_files(root: Path):
    for name in ROOT_FILES:
        path = root / name
        if path.is_file():
            yield path
    for name in CONTENT_DIRS:
        directory = root / name
        if directory.is_dir():
            yield from sorted(directory.rglob("*.md"))


def audit(root: Path) -> dict:
    root = root.resolve()
    issues = []
    scanned = 0
    links = 0
    for file in markdown_files(root):
        scanned += 1
        rel = file.relative_to(root).as_posix()
        for line, target in extract_links(file.read_text(encoding="utf-8")):
            links += 1
            candidate = (file.parent / target).resolve()
            if not candidate.is_relative_to(root):
                issues.append({"kind": "link-outside-repo", "path": rel, "line": line, "target": target})
            elif not candidate.exists():
                issues.append({"kind": "broken-local-link", "path": rel, "line": line, "target": target})
    return {
        "scope": "All Markdown in tutorials/, docs/, Sacred/ and curriculum root indexes",
        "files_scanned": scanned,
        "relative_links_checked": links,
        "issue_count": len(issues),
        "issues": issues,
        "notice": "Local file targets only; external URLs, anchors and educational outcomes are not validated",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()
    result = audit(args.root)
    print("Markdown files:", result["files_scanned"], "Local links:", result["relative_links_checked"], "Issues:", result["issue_count"])
    for issue in result["issues"]:
        print(f'{issue["path"]}:{issue["line"]}: {issue["kind"]}: {issue["target"]}')
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return int(args.strict and result["issue_count"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())

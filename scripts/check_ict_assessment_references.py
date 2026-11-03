#!/usr/bin/env python3
"""Check the Level 1 practice-to-gate references and their local Markdown links."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from check_tutorial_integrity import extract_links

PACKS = (
    "docs/ICT_INDEPENDENT_TRANSFER_I01_I04.md",
    "docs/ICT_INDEPENDENT_TRANSFER_I05_I11.md",
)
GATE = "tutorials/IG.md"
GUIDE = "docs/LEARNING_GUIDE.md"


def audit(root: Path) -> list[dict]:
    root = root.resolve()
    issues = []
    for name in (*PACKS, GATE, GUIDE):
        path = root / name
        if not path.is_file():
            issues.append({"kind": "missing-required-document", "path": name})
            continue
        content = path.read_text(encoding="utf-8")
        for line, target in extract_links(content):
            candidate = (path.parent / target).resolve()
            if not candidate.is_relative_to(root) or not candidate.is_file():
                issues.append({"kind": "broken-local-link", "path": name, "line": line, "target": target})
    for name in PACKS:
        for origin in (GATE, GUIDE):
            path = root / origin
            if path.is_file() and Path(name).name not in path.read_text(encoding="utf-8"):
                issues.append({"kind": "missing-practice-reference", "path": origin, "target": name})
    gate = root / GATE
    if gate.is_file():
        content = gate.read_text(encoding="utf-8")
        for module in ("I01", "I02", "I03", "I04", "I05", "I06", "I07", "I08", "I09", "I10", "I11"):
            if module not in content:
                issues.append({"kind": "missing-gate-module", "path": GATE, "module": module})
    return issues


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()
    issues = audit(args.root)
    report = {"scope": "Level 1 practice references and local links", "issues": issues, "issue_count": len(issues)}
    print(json.dumps(report, indent=2))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return int(args.strict and bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())

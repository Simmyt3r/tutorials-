#!/usr/bin/env python3
"""Audit curriculum graph IDs and stale 'not yet authored' lesson pointers.

This checks repository structure and wording only. It does not certify lesson
accuracy, current vendor interfaces, software execution, accessibility, or mastery.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

PREFIXES = sorted(
    (
        "ACC", "AGR", "AIA", "AIR", "BLC", "BUS", "CAR", "CSC", "DAN",
        "DBE", "DCL", "DEV", "DFD", "DSC", "EDU", "FIN", "GEO", "GMD",
        "GOV", "GRA", "HLT", "HWS", "ICT", "IOT", "LRN", "MAT", "MED",
        "MKT", "MLE", "MOB", "NET", "OPS", "PM", "QAE", "RES", "SDE",
        "SEC", "SFT", "TWR", "UX", "WEB", "Z", "I", "F", "E",
    ),
    key=len,
    reverse=True,
)
PREFIX_RE = "|".join(re.escape(prefix) for prefix in PREFIXES)
MODULE_ID = re.compile(
    r"\b(?:" + PREFIX_RE + r")"
    r"(?:\d{1,2}(?:\.\d+)?|G|-(?:C|G\d*|T\d+(?:\.\d+)?(?:-G)?))\b"
)

STALE_REFERENCE = re.compile(
    r"\bplanned\s*(?:[,;]\s*)?(?:not yet authored|not yet published|"
    r"not yet available|not linked|not published)\b"
    r"|\bnot yet authored\b"
    r"|\bnot yet published\b"
    r"|\blesson file not yet available\b"
    r"|\bwhen its Markdown tutorial is published\b"
    r"|(?:\[[^\]]+\]\([^)]+\)|\b[A-Z][A-Z0-9.-]*\b)\s*\((?:next\s+)?planned\)"
    r"|\bnext planned module\b"
    r"|\bplanned\s+(?:GEO-T\d+|tool labs?|prerequisite node)\b",
    re.IGNORECASE,
)


def audit(root: Path) -> dict:
    root = root.resolve()
    tutorial_dir = root / "tutorials"
    lessons = sorted(tutorial_dir.glob("*.md"))
    stems = {path.stem for path in lessons}
    graph_path = root / "tutorial graph.md"
    graph_text = graph_path.read_text(encoding="utf-8") if graph_path.exists() else ""
    graph_ids = sorted(set(MODULE_ID.findall(graph_text)))
    missing = [
        {"id": module_id, "expected_path": f"tutorials/{module_id}.md"}
        for module_id in graph_ids
        if module_id not in stems
    ]

    stale = []
    for lesson in lessons:
        for line_number, line in enumerate(
            lesson.read_text(encoding="utf-8").splitlines(), 1
        ):
            if not STALE_REFERENCE.search(line):
                continue
            targets = sorted({item for item in MODULE_ID.findall(line) if item in stems})
            if targets:
                stale.append(
                    {
                        "source": f"tutorials/{lesson.name}",
                        "line": line_number,
                        "existing_module_ids": targets,
                        "text": line.strip(),
                    }
                )

    return {
        "schema": "curriculum-node-audit-v1",
        "scope": "Graph/file coverage and stale module-status wording only",
        "lesson_file_count": len(lessons),
        "distinct_graph_module_ids": len(graph_ids),
        "missing_graph_modules": missing,
        "stale_existing_module_references": stale,
        "missing_count": len(missing),
        "stale_reference_count": len(stale),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[1]
    )
    parser.add_argument("--output", type=Path)
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit nonzero when graph IDs lack files or tutorials describe existing modules as unwritten",
    )
    args = parser.parse_args()
    result = audit(args.root)
    print("Tutorial files:", result["lesson_file_count"])
    print("Distinct graph module IDs:", result["distinct_graph_module_ids"])
    print("Missing graph files:", result["missing_count"])
    print("Stale existing-module pointers:", result["stale_reference_count"])
    for item in result["missing_graph_modules"]:
        print("MISSING", item["expected_path"], "for graph ID", item["id"])
    for item in result["stale_existing_module_references"]:
        print("STALE", item["source"], item["line"], "references", item["existing_module_ids"], ":", item["text"])
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(result, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        print("Report:", args.output)
    return (
        1
        if args.strict
        and (result["missing_count"] or result["stale_reference_count"])
        else 0
    )


if __name__ == "__main__":
    raise SystemExit(main())

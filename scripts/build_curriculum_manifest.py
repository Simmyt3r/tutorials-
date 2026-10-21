#!/usr/bin/env python3
"""Generate an evidence-honest module inventory and check declared prerequisites.

No dependency beyond Python standard library; does NOT run vendor tools or judge learning.
Run: python scripts/build_curriculum_manifest.py --output reports/curriculum-manifest.json --strict
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

MODULE_HEADING = re.compile(r"^\s*#\s+(.+)$", re.M)
FIELD = re.compile(r"^\s*\*\*(Prerequisites?|Track(?:\s*/\s*level)?|Tools?|Tool and access|Tool access|Status|Module ID|Estimated time|Duration|Time)\s*:\*\*\s*(.+)$", re.I | re.M)
MD_LINK = re.compile(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)")
IDENTITY = re.compile(r"^[A-Z][A-Z0-9]*(?:[-.][A-Z0-9]+)*$", re.I)


def collect(root: Path) -> dict:
    root = root.resolve()
    base = root / "tutorials"
    docs = sorted(base.glob("*.md"))
    records = []
    errors, editorial = [], []
    known = {p.stem: p for p in docs}
    by_case = defaultdict(list)
    for f in docs:
        by_case[f.stem.casefold()].append(f.name)
    for norm, paths in sorted(by_case.items()):
        if len(paths) > 1:
            errors.append({"kind": "duplicate-module-id-case-insensitive", "id": norm, "files": paths})
    for file in docs:
        content = file.read_text(encoding="utf-8")
        heading_match = MODULE_HEADING.search(content)
        heading = heading_match.group(1).strip() if heading_match else ""
        if not heading.startswith(file.stem + ":") and heading != file.stem and not heading.startswith(file.stem + " "):
            editorial.append({"kind": "title-id-mismatch", "id": file.stem, "title": heading})
        fields = {}
        for match in FIELD.finditer(content):
            fields.setdefault(match.group(1).lower(), match.group(2).strip())
        prereq_value = next((v for k, v in fields.items() if k.startswith("prerequisite")), "")
        prerequisites = []
        for target in MD_LINK.findall(prereq_value):
            q = unquote(target).split("/")[-1]
            if not q.endswith(".md"):
                continue
            dep = q[:-3]
            if dep != file.stem and dep not in prerequisites:
                prerequisites.append(dep)
        # Warn about a self-link rather than silently creating an impossible route.
        if file.stem + ".md" in [unquote(v).split("/")[-1] for v in MD_LINK.findall(prereq_value)]:
            errors.append({"kind": "self-prerequisite", "id": file.stem})
        for dep in prerequisites:
            if dep not in known:
                errors.append({"kind": "missing-declared-prerequisite", "id": file.stem, "requires": dep})
        tool = next((v for k, v in fields.items() if "tool" in k), None)
        track = next((v for k, v in fields.items() if "track" in k), None)
        records.append({
            "id": file.stem,
            "path": "tutorials/" + file.name,
            "title": heading,
            "prerequisite_ids_declared": prerequisites,
            "prerequisite_extraction": "explicit_prerequisites_field" if prereq_value else "requires_editor_review",
            "track": track,
            "named_tool_or_access": tool,
            "authoring_status": "file_exists",
            "technical_review": "not_verified",
            "beginner_pilot": "not_run",
            "tool_execution": "not_verified",
            "repo_url": "https://github.com/Simmyt3r/tutorials-/blob/main/tutorials/" + file.name,
        })
    deps = {m["id"]: [d for d in m["prerequisite_ids_declared"] if d in known] for m in records}
    state = {}
    stack = []

    def visit(node):
        stage = state.get(node, 0)
        if stage == 1:
            idx = stack.index(node)
            cyc = stack[idx:] + [node]
            # Report unique cycle only once with a canonical rotation.
            paths = cyc[:-1]
            start = min(range(len(paths)), key=lambda i: paths[i])
            normalized = paths[start:] + paths[:start]
            signature = " -> ".join(normalized + [normalized[0]])
            if signature not in cycle_seen:
                cycle_seen.add(signature)
                errors.append({"kind": "prerequisite-cycle", "path": normalized + [normalized[0]]})
            return
        if stage == 2:
            return
        state[node] = 1
        stack.append(node)
        for dep in deps[node]:
            visit(dep)
        stack.pop()
        state[node] = 2

    cycle_seen = set()
    for node in sorted(deps):
        visit(node)
    no_deps = sum(not m["prerequisite_ids_declared"] for m in records)
    return {
        "schema": "tutorial-manifest-v1",
        "notice": "Inventory and declared dependency audit only; no classroom/tool/rights certification",
        "lesson_count": len(records),
        "declared_dependency_edges": sum(len(v) for v in deps.values()),
        "no_explicit_declared_prerequisites": no_deps,
        "errors": errors,
        "editorial_review_flags": editorial,
        "modules": records
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()
    result = collect(args.root)
    print("Modules:", result["lesson_count"],
          "Declared edges:", result["declared_dependency_edges"],
          "Structural dependency issues:", len(result["errors"]),
          "Title flags:", len(result["editorial_review_flags"]))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print("Saved", args.output)
    return 1 if args.strict and result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

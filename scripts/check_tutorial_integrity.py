#!/usr/bin/env python3
"""Read-only repository integrity report for Markdown curriculum manuscripts.

No external Python packages, GitHub access, device tests or learner data required.
A passing report means structural consistency, NOT content accuracy or tool mastery.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote

CHECKLIST = re.compile(r"^\s*-\s+\[([ xX])\]\s+\*\*([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*(?:\\.\\d+)?)\*\*", re.M)
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
FENCE_MARKERS = ("~~~", chr(96) * 3)


def extract_links(source: str):
    """Yield candidate local links outside fenced source-code blocks."""
    fence_char = None
    fence_length = 0
    for line_number, line in enumerate(source.splitlines(), 1):
        trimmed = line.lstrip()
        token = trimmed[:3]
        if token in FENCE_MARKERS:
            n = len(trimmed) - len(trimmed.lstrip(token[0]))
            if fence_char is None:
                fence_char, fence_length = token[0], n
            elif token[0] == fence_char and n >= fence_length:
                fence_char, fence_length = None, 0
            continue
        if fence_char is not None:
            continue
        tick = chr(96)
        inline_code = re.compile(r"(?<!" + re.escape(tick) + r")(" + re.escape(tick) + r"+)(.*?)\\1(?!" + re.escape(tick) + r")")
        visible = inline_code.sub("", line)
        for match in LINK.finditer(visible):
            value = match.group(1).strip()
            if value.startswith("<") and ">" in value:
                value = value[1:value.index(">")]
            else:
                value = value.split(" ", 1)[0]
            if not value or value.startswith(("#", "/", "//")):
                continue
            if re.match(r"^[a-z][a-z0-9+.-]*:", value, re.IGNORECASE):
                continue
            name = unquote(value.split("#", 1)[0].split("?", 1)[0])
            if name:
                yield line_number, name


def audit_repository(root: Path) -> dict:
    root = root.resolve()
    lesson_dir = root / "tutorials"
    files = sorted(lesson_dir.glob("*.md")) if lesson_dir.is_dir() else []
    found = {f.stem for f in files}
    issues = []

    def report(severity: str, kind: str, path: str, detail: str, line: int | None = None):
        item = {"severity": severity, "kind": kind, "path": path, "detail": detail}
        if line is not None:
            item["line"] = line
        issues.append(item)

    tracker = root / "TODO.md"
    planned = {}
    if tracker.is_file():
        for match in CHECKLIST.finditer(tracker.read_text(encoding="utf-8")):
            ident, checked = match.group(2), match.group(1).lower() == "x"
            planned[ident] = checked
            if ident not in found:
                report("error", "missing-lesson", "TODO.md", "Checklist module missing: " + ident)
            elif not checked:
                report("warning", "unchecked-authored-lesson", "TODO.md", ident + " has a file but unchecked authoring box")
    else:
        report("error", "missing-tracker", "TODO.md", "Curriculum TODO.md is missing")

    for path in files:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(root).as_posix()
        first_heading = next((ln.strip() for ln in text.splitlines() if ln.startswith("# ")), "")
        if not first_heading.startswith("# " + path.stem):
            report("warning", "module-heading", rel, "First heading does not begin with module ID")
        if path.stem not in planned:
            report("warning", "unlisted-module", rel, "No named checklist entry found in TODO.md")
        if "mermaid" not in text.lower():
            report("warning", "diagram-unmentioned", rel, "No Mermaid reference found")
        if not re.search(r"answer|solution|model check", text, re.I):
            report("warning", "answer-unmentioned", rel, "No obvious answer/checking section")
        if not re.search(r"rubric|assessment|mastery|grading", text, re.I):
            report("warning", "assessment-unmentioned", rel, "No obvious assessment section")

        for lineno, target in extract_links(text):
            if target.startswith("/") or (len(target) > 1 and target[1] == ":"):
                continue
            candidate = (path.parent / target).resolve()
            if not candidate.is_relative_to(root):
                report("error", "link-outside-repo", rel, "Link escapes repository: " + target, lineno)
            elif not candidate.exists():
                report("error", "broken-local-link", rel, "Local target missing: " + target, lineno)

        is_open = False
        fence_type = None
        fence_width = 0
        for lineno, line in enumerate(text.splitlines(), 1):
            marker = line.lstrip()[:3]
            if marker not in FENCE_MARKERS:
                continue
            n = len(line.lstrip()) - len(line.lstrip().lstrip(marker[0]))
            if not is_open:
                is_open, fence_type, fence_width = True, marker[0], n
            elif marker[0] == fence_type and n >= fence_width:
                is_open, fence_type, fence_width = False, None, 0
        if is_open:
            report("error", "unclosed-code-fence", rel, "One Markdown code fence is not closed")

    root_files = ["README.md", "tutorial graph.md", "TODO.md"]
    for name in root_files:
        file = root / name
        if not file.is_file():
            report("error", "missing-root-file", name, "Required curriculum index missing")
            continue
        for lineno, target in extract_links(file.read_text(encoding="utf-8")):
            candidate = (file.parent / target).resolve()
            if not candidate.is_relative_to(root):
                report("error", "link-outside-repo", name, "Link escapes repository: " + target, lineno)
            elif not candidate.exists():
                report("error", "broken-local-link", name, "Local target missing: " + target, lineno)

    levels = Counter(issue["severity"] for issue in issues)
    return {
        "schema": "tutorial-integrity-v1",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "repository": str(root),
        "lesson_count": len(files),
        "checklist_module_count": len(planned),
        "checked_checklist_count": sum(planned.values()),
        "missing_lesson_count": len([x for x in planned if x not in found]),
        "errors": levels["error"],
        "warnings": levels["warning"],
        "issues": issues,
        "scope_warning": "Structural audit only; not a software, clinical, safety or novice classroom validation",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only Markdown curriculum structure audit")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, default=None, help="Optional JSON report file")
    parser.add_argument("--strict", action="store_true", help="Exit nonzero if structural errors are found")
    args = parser.parse_args()
    result = audit_repository(args.root)
    print("Tutorial Markdown files:", result["lesson_count"])
    print("Checklist modules:", result["checklist_module_count"])
    print("Errors:", result["errors"], "Warnings:", result["warnings"])
    print("Structural check only: tool and novice testing still required.")
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print("Report:", args.output)
    return 1 if args.strict and result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

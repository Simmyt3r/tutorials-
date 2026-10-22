#!/usr/bin/env python3
"""Create a current, traceable editorial-warning report for ALL lesson files.

Unlike the historical 'nine warnings' summary, this report names the exact modules
and reasons *at the commit where it runs*. Flags require human review and do not
mean the lesson is bad or that any tool was executed.
"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

ANSWER = re.compile(r"^#{2,4}\s+.*(?:worked|answer|solution|model|verification|expected|guided checkpoint|checking|review questions)", re.I | re.M)
ASSESS = re.compile(r"^#{2,4}\s+.*(?:rubric|assessment|mastery|grading|evaluation|scoring|review)", re.I | re.M)
PREREQ = re.compile(r"^\s*\*\*(?:(?:Required\s+)?(?:Prerequisites?|Prior lessons|Prerequisite lessons))(?:\s*\([^)]*\))?\s*:\*\*", re.I | re.M)


def inspect(root: Path) -> dict:
    flags = []
    main_lessons = sorted((root / "tutorials").glob("*.md"))
    sacred_lessons = sorted((root / "Sacred").glob("SAC*.md"))
    lessons = main_lessons + sacred_lessons
    for lesson in lessons:
        body = lesson.read_text(encoding="utf-8")
        if not ANSWER.search(body):
            flags.append({"id": lesson.stem, "path": lesson.relative_to(root).as_posix(),
                          "kind": "no-explicit-model-answer-heading",
                          "review_decision": "needs-manual-review",
                          "reason": "A clear worked outcome or checking heading could not be located; narrative may still contain one."})
        if not ASSESS.search(body):
            flags.append({"id": lesson.stem, "path": lesson.relative_to(root).as_posix(),
                          "kind": "no-explicit-assessment-heading",
                          "review_decision": "needs-manual-review",
                          "reason": "A clearly labelled rubric or evidence gate was not located."})
        if not PREREQ.search(body):
            flags.append({"id": lesson.stem, "path": lesson.relative_to(root).as_posix(),
                          "kind": "prerequisite-field-needs-review",
                          "review_decision": "informational",
                          "reason": "Prerequisites may be explained in another format; inspect actual learning path."})
    return {"schema": "tutorial-editorial-flags-v1", "lesson_count": len(lessons),
            "main_tutorial_count": len(main_lessons), "sacred_lesson_count": len(sacred_lessons),
            "scope": "Current heading-based screening of main tutorials and Sacred mini-platform studies; not a human competency review",
            "flags": flags, "flag_count": len(flags)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    result = inspect(args.root.resolve())
    print("Editorial scan scope:", result["main_tutorial_count"], "main tutorials +", result["sacred_lesson_count"], "Sacred lessons =", result["lesson_count"], "documents")
    print("Editorial flags:", result["flag_count"])
    print("Every item is a review prompt, not an automatically failed course.")
    for item in result["flags"]:
        print("FLAG", item["id"], item["kind"], ":", item["reason"])
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

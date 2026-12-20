#!/usr/bin/env python3
"""Check a complete LaTeX log, optionally with the build status and fresh PDF."""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path


LATEX = re.compile(r"LaTeX (?:Font )?Warning: (.*)")
PACKAGE = re.compile(r"(Package|Class) (\S+) Warning: (.*)")
BOX = re.compile(r"(Overfull|Underfull) \\([hv])box")
MISSING = re.compile(r"Missing character: (.*)")
ERROR = re.compile(r"^(?:!|Emergency stop|Fatal error|.+\.\w+:\d+: )")
OUTPUT = re.compile(r"^Output written on .+ \([1-9]\d* pages?(?:, \d+ bytes)?\)\.")
BLOCKING = {
    "undefined references", "summary: undefined references",
    "undefined citations", "summary: undefined citations",
    "duplicate labels", "missing characters",
}


def unfold(text: str) -> list[str]:
    """A new diagnostic takes precedence over TeX's 79-column wrapping."""
    out: list[str] = []
    wrapped = False
    for line in text.splitlines():
        if wrapped and not line.startswith("Output written on ") and not any(
            pattern.search(line) for pattern in (ERROR, LATEX, PACKAGE, BOX, MISSING)
        ):
            out[-1] += line
        else:
            out.append(line)
        # Engines may count bytes or characters. Never measure the joined text.
        wrapped = len(line.encode("utf-8")) >= 79
    return out


def classify_latex_warning(msg: str) -> str:
    low = msg.lower()
    if "there were undefined references" in low:
        return "summary: undefined references"
    if "there were undefined citations" in low:
        return "summary: undefined citations"
    if "reference" in low and "undefined" in low:
        return "undefined references"
    if "citation" in low and "undefined" in low:
        return "undefined citations"
    if "multiply defined" in low or "multiply-defined" in low:
        return "duplicate labels"
    if "float too large" in low:
        return "float too large"
    if "marginpar" in low:
        return "marginpar"
    if "missing character" in low:
        return "missing characters"
    if "font" in low:
        return "font warnings"
    if "rerun" in low:
        return "rerun requested"
    return "other LaTeX warnings"


def check_outputs(log: Path, pdf: Path, marker: Path) -> list[str]:
    """Check both artifacts against a marker created before compilation."""
    problems = []
    try:
        start = marker.stat().st_mtime_ns
        for path in (log, pdf):
            if path.stat().st_mtime_ns <= start:
                problems.append(f"not newer than build marker: {path}")
        with pdf.open("rb") as f:
            if f.read(5) != b"%PDF-":
                problems.append(f"missing PDF header: {pdf}")
    except OSError as exc:
        problems.append(str(exc))
    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("log", type=Path)
    ap.add_argument("--all", action="store_true", help="fail on any warning")
    ap.add_argument("--build-exit-code", type=int, help="exit code from the compiler or latexmk")
    ap.add_argument("--pdf", type=Path, help="expected PDF from this build (requires --since)")
    ap.add_argument("--since", type=Path, help="marker file touched before the build")
    args = ap.parse_args()
    if (args.pdf is None) != (args.since is None):
        ap.error("supply --pdf and --since together")

    try:
        lines = unfold(args.log.read_text(encoding="utf-8", errors="replace"))
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    errors: list[str] = []
    missing: list[str] = []
    latex_warns: Counter[str] = Counter()
    pkg_warns: Counter[str] = Counter()
    box_warns: Counter[str] = Counter()

    for line in lines:
        if ERROR.match(line):
            errors.append(line.lstrip("!").strip())
        elif m := BOX.search(line):
            box_warns[f"{m.group(1).lower()} {m.group(2)}box"] += 1
        elif m := PACKAGE.search(line) or LATEX.search(line) or MISSING.search(line):
            category = classify_latex_warning(m.group())
            if m.re is PACKAGE and category not in BLOCKING:
                pkg_warns[f"{m.group(1).lower()} {m.group(2)}"] += 1
            else:
                latex_warns[category] += 1
            if category == "missing characters":
                missing.append(line)

    if not any(OUTPUT.match(line) for line in lines):
        errors.append("incomplete log or no output pages")
    if args.build_exit_code:
        errors.append(f"build exit code: {args.build_exit_code}")
    if args.pdf:
        errors.extend(check_outputs(args.log, args.pdf, args.since))

    total_warns = sum(latex_warns.values()) + sum(pkg_warns.values()) + sum(box_warns.values())
    overfull = box_warns["overfull hbox"] + box_warns["overfull vbox"]

    print(f"log: {args.log}")
    print(f"errors: {len(errors)}")
    for e in errors[:20]:
        print(f"  ! {e}")
    if len(errors) > 20:
        print(f"  ... {len(errors) - 20} more")

    print(f"LaTeX warnings: {sum(latex_warns.values())}")
    for k, v in latex_warns.most_common():
        print(f"  {k}: {v}")
    for message in dict.fromkeys(missing):
        print(f"  {message}")

    print(f"package/class warnings: {sum(pkg_warns.values())}")
    for k, v in pkg_warns.most_common():
        print(f"  {k}: {v}")

    print(f"box warnings: {sum(box_warns.values())}")
    for k, v in box_warns.most_common():
        print(f"  {k}: {v}")

    print(f"total warnings: {total_warns}")
    failed = bool(errors or overfull or BLOCKING.intersection(latex_warns))
    if args.all and total_warns:
        failed = True
    print(f"result: {'FAIL' if failed else 'PASS'}")
    return 1 if failed else 0


if __name__ == "__main__":
    # Redirected Windows streams may not support the missing glyph itself.
    sys.stdout.reconfigure(errors="backslashreplace")
    sys.exit(main())

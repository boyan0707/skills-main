#!/usr/bin/env python3
"""Summarize a LaTeX .log file: errors, warnings by category, box warnings, refs.

Usage: python check_texlog.py path/to/main.log [--all]

Exit code is 1 when the build has errors, unresolved references or citations,
duplicate labels, or overfull boxes; 0 otherwise. --all also fails on any
warning.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path


def unfold(text: str) -> list[str]:
    """Rejoin lines hard-wrapped by TeX at the log's max_print_line width."""
    out: list[str] = []
    for line in text.splitlines():
        if out and len(out[-1]) >= 79 and not line.startswith("!"):
            out[-1] += line
        else:
            out.append(line)
    return out


def classify_latex_warning(msg: str) -> str:
    low = msg.lower()
    if "there were undefined references" in low:
        return "summary: undefined references"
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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("log", type=Path)
    ap.add_argument("--all", action="store_true", help="fail on any warning")
    args = ap.parse_args()

    if not args.log.is_file():
        print(f"error: log not found: {args.log}", file=sys.stderr)
        return 2

    lines = unfold(args.log.read_text(encoding="utf-8", errors="replace"))

    errors: list[str] = []
    latex_warns: Counter[str] = Counter()
    pkg_warns: Counter[str] = Counter()
    box_warns: Counter[str] = Counter()
    emergency = 0

    latex_re = re.compile(r"LaTeX (?:Font )?Warning: (.*)")
    pkg_re = re.compile(r"(Package|Class) (\S+) Warning: (.*)")
    box_re = re.compile(r"(Overfull|Underfull) \\([hv])box")
    missing_re = re.compile(r"Missing character: (.*)")
    fatal_re = re.compile(r"^(?:Emergency stop|Fatal error)")

    for line in lines:
        if line.startswith("!"):
            errors.append(line[1:].strip())
            continue
        if fatal_re.search(line):
            emergency += 1
            errors.append(line.strip())
            continue
        m = box_re.search(line)
        if m:
            box_warns[f"{m.group(1).lower()} {m.group(2)}box"] += 1
            continue
        m = pkg_re.search(line)
        if m:
            pkg_warns[f"{m.group(1).lower()} {m.group(2)}"] += 1
            continue
        m = latex_re.search(line)
        if m:
            latex_warns[classify_latex_warning(m.group(1))] += 1
            continue
        m = missing_re.search(line)
        if m:
            latex_warns["missing characters"] += 1

    total_warns = sum(latex_warns.values()) + sum(pkg_warns.values()) + sum(box_warns.values())
    unresolved = latex_warns["undefined references"] + latex_warns["undefined citations"]
    duplicates = latex_warns["duplicate labels"]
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

    print(f"package/class warnings: {sum(pkg_warns.values())}")
    for k, v in pkg_warns.most_common():
        print(f"  {k}: {v}")

    print(f"box warnings: {sum(box_warns.values())}")
    for k, v in box_warns.most_common():
        print(f"  {k}: {v}")

    print(f"total warnings: {total_warns}")
    failed = bool(errors or unresolved or duplicates or overfull or emergency)
    if args.all and total_warns:
        failed = True
    print(f"result: {'FAIL' if failed else 'PASS'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

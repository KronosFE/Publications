#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-065 (canonical 2.58) public-canon verifier, Dec 2026 Edition.

Confirms that the paper HTML holds every public-canon anchor listed in
inputs/KFE-065_public_anchors.json (require_present) and that the fixed
competing-interests line is present exactly. Public-safe: it checks only for
presence of frozen public values; it enumerates no forbidden internal values.

Usage:  python3 KFE-065_verify_canon.py
Exit non-zero on any missing anchor or a wrong competing-interests line.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(HERE, "..")
PAPER_FOLDER = os.path.join(PKG, "..")

COMPETING = "The authors declare no competing financial interests."


def find_paper_html():
    for fn in sorted(os.listdir(PAPER_FOLDER)):
        if fn.endswith(".html"):
            return os.path.join(PAPER_FOLDER, fn)
    return None


def main():
    anchors = json.load(open(os.path.join(PKG, "inputs", "KFE-065_public_anchors.json"),
                              encoding="utf-8"))
    required = anchors.get("require_present", [])

    html_path = find_paper_html()
    if not html_path:
        sys.exit("FAIL: paper HTML not found next to the package")
    html = open(html_path, encoding="utf-8", errors="ignore").read()

    missing = [v for v in required if v not in html]
    if missing:
        for v in missing:
            print(f"  MISSING anchor: {v}")
        sys.exit(f"FAIL: {len(missing)} public-canon anchor(s) missing from {os.path.basename(html_path)}")

    if COMPETING not in html:
        sys.exit("FAIL: exact competing-interests line not found")

    # multi-author paper: the plural line "The authors declare ..." is the required form (founder decision 2026-12-02)

    print(f"  checked {len(required)} public-canon anchors in {os.path.basename(html_path)}")
    print("  OK: public canon anchors present; competing-interests statement exact.")


if __name__ == "__main__":
    main()

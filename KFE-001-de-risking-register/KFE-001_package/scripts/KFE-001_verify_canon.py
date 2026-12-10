#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-001, public canon checker (Dec 2026 Edition, v2).

Positive reproducibility check: confirms the published paper carries the public
canon anchors and the fixed competing-interests statement. Reads the public
anchor deck (inputs/KFE-001_public_anchors.json) and the paper HTML.

Run:  python3 KFE-001_verify_canon.py

(The full internal firewall sweep, forbidden-value and leak-pattern checks , 
runs at build time and is not part of this public package.)
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.normpath(os.path.join(HERE, ".."))
# the paper HTML is named by its full-title slug (no KFE prefix); it is the only
# .html at the folder root, so find it rather than hard-coding the name.
_html = sorted(glob.glob(os.path.join(PKG, "..", "*.html")))
PAPER = _html[0] if _html else os.path.join(PKG, "..", "paper.html")
ANCHORS = os.path.join(PKG, "inputs", "KFE-001_public_anchors.json")
CI_LINE = "The author declares no competing financial interests."


def main():
    anchors = json.load(open(ANCHORS, encoding="utf-8"))
    html = open(PAPER, encoding="utf-8").read()
    errs = []
    for v in anchors.get("require_present", []):
        if v not in html:
            errs.append(f"required public canon value missing: {v}")
    if CI_LINE not in html:
        errs.append("competing-interests line missing or altered")

    print(f"KFE-001 public canon check -> {os.path.basename(PAPER)}")
    for e in errs:
        print("  FAIL:", e)
    if errs:
        sys.exit(1)
    print("  OK: public canon anchors present; competing-interests statement exact.")


if __name__ == "__main__":
    main()

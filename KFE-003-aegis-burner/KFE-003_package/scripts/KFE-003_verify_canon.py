#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-003 (Aegis forward-base burner), public canon checker (Dec 2026 Edition, v2).

Positive reproducibility check: confirms the published paper carries the public
canon anchors and the fixed competing-interests statement. Reads the public
anchor deck (inputs/KFE-003_public_anchors.json) and the paper HTML.

Run:  python3 KFE-003_verify_canon.py

(The full internal firewall sweep, forbidden-value and leak-pattern checks,
runs at build time and is not part of this public package.)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.normpath(os.path.join(HERE, ".."))
PAPER = os.path.normpath(os.path.join(PKG, "..", "the-aegis-forward-base-burner-q-e-closure-plug-requirement.html"))
ANCHORS = os.path.join(PKG, "inputs", "KFE-003_public_anchors.json")
CI_LINE = "The authors declare no competing financial interests."


def main():
    anchors = json.load(open(ANCHORS, encoding="utf-8"))
    html = open(PAPER, encoding="utf-8").read()
    errs = []
    for v in anchors.get("require_present", []):
        if v not in html:
            errs.append(f"required public canon value missing: {v}")
    if CI_LINE not in html:
        errs.append("competing-interests line missing or altered")

    print(f"KFE-003 public canon check -> {os.path.basename(PAPER)}")
    for e in errs:
        print("  FAIL:", e)
    if errs:
        sys.exit(1)
    print("  OK: public canon anchors present; competing-interests statement exact.")


if __name__ == "__main__":
    main()

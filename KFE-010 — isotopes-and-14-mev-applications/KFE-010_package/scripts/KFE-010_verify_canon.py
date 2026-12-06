#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-010 (medical-isotope mission), public canon checker (Dec 2026 Edition, v2).

Positive reproducibility check: confirms the published paper carries the public
canon anchors and the fixed competing-interests statement. Reads the public anchor
deck (inputs/KFE-010_public_anchors.json) and the paper HTML (globbed from the
paper folder, so it is robust to the full-title SEO filename).

Run:  python3 KFE-010_verify_canon.py

(The full internal firewall sweep, with the complete leak-pattern enumeration,
runs at build time from _BUILD and is not part of this public package.)
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.normpath(os.path.join(HERE, ".."))
FOLDER = os.path.normpath(os.path.join(PKG, ".."))
ANCHORS = os.path.join(PKG, "inputs", "KFE-010_public_anchors.json")
CI_LINE = "The authors declare no competing financial interests."


def find_paper():
    cands = [p for p in glob.glob(os.path.join(FOLDER, "*.html"))]
    if not cands:
        print("  FAIL: no paper HTML found in", FOLDER)
        sys.exit(1)
    return max(cands, key=os.path.getsize)


def main():
    anchors = json.load(open(ANCHORS, encoding="utf-8"))
    paper = find_paper()
    html = open(paper, encoding="utf-8").read()
    errs = []
    for v in anchors.get("require_present", []):
        if v not in html:
            errs.append(f"required public canon value missing: {v}")
    if CI_LINE not in html:
        errs.append("competing-interests line missing or altered")

    print(f"KFE-010 public canon check -> {os.path.basename(paper)}")
    for e in errs:
        print("  FAIL:", e)
    if errs:
        sys.exit(1)
    print("  OK: public canon anchors present; competing-interests statement exact.")


if __name__ == "__main__":
    main()

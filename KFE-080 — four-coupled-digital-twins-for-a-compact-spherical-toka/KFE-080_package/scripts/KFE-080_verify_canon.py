#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-080 (four coupled digital twins for a compact spherical-tokamak breeder:
multi-rate co-simulation, propagated uncertainty, and a real-time
self-consistency monitor, canonical 2.73), public canon checker
(Dec 2026 Edition, v2).

Positive reproducibility check: confirms the published paper carries the public
canon anchors and the fixed competing-interests statement. Reads the public anchor
deck (inputs/KFE-080_public_anchors.json) and the paper HTML (located by glob, so
the full-title SEO filename need not be hard-coded).

Run:  python3 KFE-080_verify_canon.py

(The full internal firewall sweep, with the complete leak-pattern enumeration,
runs at build time from _BUILD and is not part of this public package.)
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.normpath(os.path.join(HERE, ".."))
FOLDER = os.path.normpath(os.path.join(PKG, ".."))
ANCHORS = os.path.join(PKG, "inputs", "KFE-080_public_anchors.json")
CI_LINE = "The authors declare no competing financial interests."


def find_paper():
    cands = [p for p in glob.glob(os.path.join(FOLDER, "*.html"))]
    if not cands:
        print("  FAIL: no paper HTML found next to the package")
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

    print(f"KFE-080 public canon check -> {os.path.basename(paper)}")
    for e in errs:
        print("  FAIL:", e)
    if errs:
        sys.exit(1)
    print("  OK: public canon anchors present; competing-interests statement exact.")


if __name__ == "__main__":
    main()

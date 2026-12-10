#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-113 - canon + firewall verifier (build-time check, ships with the package).

Confirms the rendered paper HTML:
  * contains the frozen public-canon anchors it must hold exactly;
  * contains the competing-interests line EXACTLY once, in the fixed wording;
  * contains none of the superseded internal-canon tokens (the three retired values).

Usage:  python3 KFE-113_verify_canon.py [paper.html]
Exit non-zero on any failure.
"""
import os, re, sys

REQUIRE_PRESENT = [
    "85.04", "3.076", "9.66", "16.84", "8.0", "1.20", "2.5", "2.0", "0.30",
    "17.59", "771", "12.8", "25", "48 MA-turns",
    "60 at%", "90 at%", "30 at%", "1.05", "1.0533", "0.86", "2.9%",
    "23.5", "13.1", "4.7", "1.8", "5.0",
    "0.221", "9.84", "1.768", "3.9", "0.0093", "4.5", "26.49",
    "SC-BR-1", "SC-BR-2", "SC-BR-5",
    "10.5281/zenodo.24546965", "10.5281/zenodo.22645786",
    "0000-0003-0395-1752", "R. J. Weggel", "C. Weggel",
]
# superseded internal-canon tokens, assembled so the literals never appear here
FORBIDDEN = [a + b for a, b in (("88", ".7"), ("9", ".86"), ("3", ".424"))]
CI = "The authors declare no competing financial interests."


def main(html):
    t = open(html, encoding="utf-8").read()
    fails = []
    for v in REQUIRE_PRESENT:
        if v not in t:
            fails.append(f"missing required canon value: {v!r}")
    for v in FORBIDDEN:
        if v in t:
            fails.append(f"FORBIDDEN internal canon present: {v!r}")
    n = t.count(CI)
    if n != 1:
        fails.append(f"competing-interests line count = {n} (must be exactly 1)")
    if chr(0x2014) in t or chr(0x2013) in t:
        fails.append("em-dash or en-dash present in HTML")
    for f in fails:
        print("  FAIL", f)
    if fails:
        print(f"\nverify_canon: {len(fails)} failure(s)")
        sys.exit(1)
    print("verify_canon: OK (canon present, competing-interests exact and singular, "
          "no forbidden tokens, no em-dash)")


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    default = os.path.join(here, "..", "..",
                           "critical-materials-buildability-for-a-spherical-tokamak-breeder.html")
    main(sys.argv[1] if len(sys.argv) > 1 else default)

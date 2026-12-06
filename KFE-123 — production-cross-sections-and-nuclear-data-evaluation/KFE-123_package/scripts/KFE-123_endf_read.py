#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""KFE-123 (Dec 2026 Edition): minimal ENDF-6 MF3 reader.

Returns the cross section sigma(E) for a given MT from an ENDF-6 evaluated file, with the ENDF
interpolation laws 1-5. Standard library only.

Usage (library function):  xs = read_mf3(text, mt);  value(xs, E_eV) -> barn.

Input files are the official ENDF/B-VIII.0 neutron sublibrary files (e.g. n-042_Mo_100.endf). They are
NOT redistributed in this package; download ENDF-B-VIII.0_neutrons.zip from the NNDC at Brookhaven
National Laboratory, https://www.nndc.bnl.gov/endf-b8.0/ , and unzip it. Used by KFE-123_endf_build.py.
"""
import math, re


def f(s):
    s = s.strip()
    if not s:
        return 0.0
    s = re.sub(r"(?<=[0-9.])([+-])(\d+)$", r"e\1\2", s)
    return float(s)


def read_mf3(text, mt):
    lines = [l for l in text.splitlines() if len(l) >= 75 and l[70:72].strip() == "3" and l[72:75].strip() == str(mt)]
    if len(lines) < 3:
        return None
    c = lines[1]
    nr, npts = int(c[44:55]), int(c[55:66])
    vals = []
    for l in lines[2:]:
        for i in range(6):
            fld = l[11 * i:11 * i + 11]
            if fld.strip():
                vals.append(fld)
    ints = [int(f(v)) for v in vals[:2 * nr]]
    nbt, law = ints[0::2], ints[1::2]
    xy = [f(v) for v in vals[2 * nr:2 * nr + 2 * npts]]
    return {"E": xy[0::2], "S": xy[1::2], "nbt": nbt, "law": law}


def value(xs, e):
    E, S = xs["E"], xs["S"]
    if e < E[0] or e > E[-1]:
        return 0.0
    for i in range(len(E) - 1):
        if E[i] <= e <= E[i + 1]:
            break
    k = 0
    while k < len(xs["nbt"]) and i + 1 >= xs["nbt"][k]:
        k += 1
    law = xs["law"][min(k, len(xs["law"]) - 1)]
    x0, x1, y0, y1 = E[i], E[i + 1], S[i], S[i + 1]
    if x1 == x0:
        return y1
    if law == 1:
        return y0
    if law == 2 or (law in (3, 4, 5) and (x0 <= 0 or y0 <= 0 or y1 <= 0)):
        return y0 + (y1 - y0) * (e - x0) / (x1 - x0)
    if law == 3:
        return y0 + (y1 - y0) * math.log(e / x0) / math.log(x1 / x0)
    if law == 4:
        return y0 * math.exp(math.log(y1 / y0) * (e - x0) / (x1 - x0))
    return y0 * math.exp(math.log(y1 / y0) * math.log(e / x0) / math.log(x1 / x0))

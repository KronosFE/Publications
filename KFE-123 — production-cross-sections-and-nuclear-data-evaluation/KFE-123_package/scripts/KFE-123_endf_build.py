#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""KFE-123 (Dec 2026 Edition): build the ENDF/B-VIII.0 cross-section data used by the record.

For the eight fast production and reference channels, reads MF3 from the official ENDF/B-VIII.0
neutron files and writes (i) the pointwise cross section at 14.1 MeV, (ii) the average over a Gaussian
DT line centred at 14.1 MeV with FWHM 0.25 MeV, and (iii) the excitation curve from 1 to 20 MeV in
0.5 MeV steps, all in millibarn, to endf_b8_kfe123.json and curve_*.csv in OUT_DIR. The package CSVs
data/KFE-123_xsec_n2n_Mo100.csv, data/KFE-123_xsec_np_Zn67.csv and data/KFE-123_sigma_14MeV.csv are
taken from that output.

The ENDF files are NOT redistributed here. Download ENDF-B-VIII.0_neutrons.zip from the NNDC at
Brookhaven National Laboratory, https://www.nndc.bnl.gov/endf-b8.0/ , unzip it, and pass the folder
holding the n-*.endf files as ENDF_DIR.

Run:  python3 KFE-123_endf_build.py ENDF_DIR OUT_DIR
"""
import sys, os, json, math, csv, importlib.util
_spec = importlib.util.spec_from_file_location(
    "kfe123_endf_read", os.path.join(os.path.dirname(os.path.abspath(__file__)), "KFE-123_endf_read.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
read_mf3, value = _mod.read_mf3, _mod.value
if len(sys.argv) != 3:
    sys.exit("usage: python3 KFE-123_endf_build.py ENDF_DIR OUT_DIR")
X, OUT = sys.argv[1], sys.argv[2]
R = [('27Al(n,a)24Na','n-013_Al_027.endf',107,'standard'),('58Ni(n,p)58Co','n-028_Ni_058.endf',103,'dosimetry'),
     ('100Mo(n,2n)99Mo','n-042_Mo_100.endf',16,'Mo-99 to Tc-99m'),('90Zr(n,2n)89Zr','n-040_Zr_090.endf',16,'Zr-89'),
     ('32S(n,p)32P','n-016_S_032.endf',103,'P-32'),('64Zn(n,p)64Cu','n-030_Zn_064.endf',103,'Cu-64'),
     ('47Ti(n,p)47Sc','n-022_Ti_047.endf',103,'Sc-47'),('67Zn(n,p)67Cu','n-030_Zn_067.endf',103,'Cu-67')]
def getxs(fn, mt):
    t = open(os.path.join(X, fn)).read(); r = read_mf3(t, mt)
    if r is None and mt == 103:
        parts = [p for p in (read_mf3(t, m) for m in range(600, 650)) if p]
        return lambda e: sum(value(p, e) for p in parts)
    return lambda e: value(r, e)
grid = [round(x * 0.5, 1) for x in range(2, 41)]  # 1..20 MeV
res = {'library': 'ENDF/B-VIII.0 (NNDC, ENDF-B-VIII.0_neutrons.zip, released 2018-02)', 'reactions': []}
# DT line: Gaussian, FWHM 0.25 MeV (thermal broadening at ~10-20 keV ion temperature is ~0.2-0.4 MeV)
sig = 0.25 / 2.3548
pts = [14.1 + sig * (k / 10.0) for k in range(-40, 41)]
w = [math.exp(-0.5 * ((p - 14.1) / sig) ** 2) for p in pts]
for name, fn, mt, prod in R:
    f = getxs(fn, mt)
    curve = [[e, round(f(e * 1e6) * 1000, 3)] for e in grid]
    point = f(14.1e6) * 1000
    avg = sum(wi * f(p * 1e6) for wi, p in zip(w, pts)) / sum(w) * 1000
    res['reactions'].append({'reaction': name, 'product': prod, 'MT': mt, 'file': fn,
                             'sigma_14p1_mb': round(point, 1), 'sigma_DT_avg_mb': round(avg, 1), 'curve_MeV_mb': curve})
    with open(os.path.join(OUT, 'curve_' + fn.split('_', 1)[1].replace('.endf', '') + f'_MT{mt}.csv'), 'w') as g:
        g.write('energy_MeV,ENDF_B_VIII_0_mb\n' + ''.join(f'{e},{s}\n' for e, s in curve))
json.dump(res, open(os.path.join(OUT, 'endf_b8_kfe123.json'), 'w'), indent=1)
for r in res['reactions']: print(f"{r['reaction']:18s} 14.1: {r['sigma_14p1_mb']:8.1f} mb   DT-avg: {r['sigma_DT_avg_mb']:8.1f} mb")

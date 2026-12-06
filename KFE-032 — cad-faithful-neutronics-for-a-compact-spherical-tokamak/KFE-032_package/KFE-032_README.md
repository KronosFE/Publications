# KFE-032: CAD-Faithful Neutronics for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.25.
DOI **10.5281/zenodo.24546830** (supersedes 10.5281/zenodo.22645881).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
CAD-faithful neutronics for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder. Tritium
self-sufficiency must survive the geometry a machine is actually built to, not the idealised radial shell that sets
the physics target. A breeding blanket is designed twice: first as a clean one-dimensional radial stack that fixes
the targets, then as a fabricated assembly threaded with ports and divertor penetrations that leak neutrons the
one-dimensional model never sees. The customary way to bridge the gap, multiplying the one-dimensional ratio by an
assumed coverage factor, replaces a physics calculation with a guess at the one number that decides whether the fuel
cycle closes. This record does the honest thing instead: it transports 14 MeV neutrons directly on the as-built
engineering CAD through a volume-exact STEP to watertight-mesh to DAGMC to OpenMC chain, resolves the real ports and
divertor penetrations, and measures the net tritium-breeding ratio.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Net TBR clears self-sufficiency, serial BV-05B.** With real ports and divertor penetrations resolved, the net
  tritium-breeding ratio is **1.120** in the preferred single-null configuration and **1.072** in double-null, both
  above the **1.05** self-sufficiency gate, each with a statistical error of order 10^-4 in the ratio.
- **The port penalty is measured, not assumed, serial BV-05B.** The port-free intact torus breeds **1.262**;
  resolving the real penetrations costs **0.142** (single-null) and **0.190** (double-null), the first-order term a
  one-dimensional coverage factor must guess and a CAD-faithful model measures by the ray-fire streaming query.
- **The conversion is volume-exact, serial BR-L2-A22.** On the torus-shell verification solid the faceted geometry
  reproduces the analytic breeder volume to a ratio of **1.000**, and returns a per-source breeding ratio of
  **1.0145 plus or minus 0.0039**, a nuclear heating of **12.63 MeV** per source neutron, and a leakage fraction of
  **0.1505**, on a 0.31 MB geometry file; the full pipeline runs in 89.5 s, so the check runs per design revision.
- **The neutron economy closes, serial BV-05B.** The single-null budget decomposes into **0.404** inboard and
  **0.716** outboard (outboard carries about **64%**), with a beryllium (n,2n) multiplication of M minus 1 =
  **0.396** giving M = 1.396 available; 1.120 are consumed in breeding and 0.276 go to parasitic absorption and
  leakage.
- **The breeding ladder agrees, serials BR-L2-A7, BR-L2-A7b, P3-NEUT.** As-drawn the blanket breeds **1.026** (low
  Be packing) to **1.062** (high), rising to 1.18 to 1.20 with a dedicated 5 cm beryllium layer; a realistic 3-D
  arbiter sits at 1.15 to 1.20; and a full ENDF/B-VIII.0 constructive-solid cross-check returns **1.161 / 1.118**.
  The CAD-faithful value is the conservative, build-anchored rung.
- **Design point, serial BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW; a 14.06 MeV plasma source normalised to P_fus / E_fus =
  3.02e19 n/s, with every extensive result reported per source neutron.

## The honest finding
The reported TBR is a **beginning-of-life** ratio. Lithium-6 burnup over the operating life depletes the breeder and
lowers the TBR with fluence; that time integration is not performed here and is the one open item. It is bounded, not
ignored: the enrichment and packing headroom already visible in the breeding ladder, the 1.18 to 1.20 reachable with
a dedicated multiplier layer and higher lithium-6 enrichment, is the reserve against burnup, and the time-resolved
depletion is quantified in the real-time tritium-accountancy twin. We report the burnup integration as an open gate
rather than a solved number.

## Contents of this package
```
KFE-032_README.md             this file
KFE-032_CITATION.cff          machine-readable citation
KFE-032_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-032_RELATED.md            human-readable interlink index
KFE-032_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-032_REPRODUCE.md          environment + step-by-step re-run
KFE-032_DATA_DICTIONARY.md    field definitions for every data file
KFE-032_NOTICE.md             copyright + rights + no-competing-interests
KFE-032_LICENSE               Apache-2.0 (code / scripts)
KFE-032_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-032_CONTACT.md            public contact -> /contact
KFE-032_MANIFEST.txt          file list (generated)
KFE-032_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-032_public_anchors.json
data/     KFE-032_canonical_anchors.csv · KFE-032_ladder.csv · KFE-032_port_penalty.csv · KFE-032_economy.csv · KFE-032_gates.csv/.json
figures/  KFE-032_fig1_ladder.{png,svg} · KFE-032_fig2_port_penalty.{png,svg} · KFE-032_fig3_economy.{png,svg} · KFE-032_figures_index.csv
scripts/  KFE-032_make_figures.py · KFE-032_verify_canon.py · KFE-032_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-032_make_figures.py        # regenerate all three figures from data/
python3 KFE-032_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim,
and economics is reported separately and is not part of this deposit. The centrepost of the breeder is a dedicated
radiation shield at 16.84 T, not a breeding region, and is a distinct magnet from the burner plug coil at 26.49 T.
The first-principles transport ran on a GPU high-performance-computing campaign; the analytic and ladder checks were
cross-checked on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**

# KFE-039: Breeding-Blanket and Neutron-Multiplier Concept Down-Select for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.32.
DOI **10.5281/zenodo.24546843** (supersedes 10.5281/zenodo.22645937).
Authors: P. I. Ford, R. J. Weggel, C. F. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The concept down-select for the blanket and neutron multiplier of **Hyperion**, the compact negative-triangularity
spherical-tokamak breeder. For a breeder whose mission is tritium, helium-3 and 14 MeV neutrons, never net
electricity, the blanket is the product line, and its design reduces to a down-select on one axis: the net tritium
breeding ratio (TBR) against the self-sufficiency bar. This record states the coupled neutron-transport,
fuel-cycle, conjugate-heat-transfer and permeation problems formally, ranks the candidate blanket and multiplier
concepts on a common one-dimensional (full-coverage) continuous-energy Monte-Carlo footing, and states the selection: a
beryllium-multiplied ceramic baseline with a self-cooled-lithium blanket as the thermally robust alternative.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The TBR ladder by concept, gates BR-L2-A7, BR-L2-A11h, BR-L2-A7u.** A bare recipe with no dedicated multiplier
  breeds only **0.742** (sub-unity, a hard no-go); a beryllium-packed ceramic breeder (Be **9.6 to 11.8 vol%**)
  reaches net TBR **1.026 to 1.062**; a dedicated 5 cm solid-beryllium layer placed ahead of the breeder lifts the
  same lever to **1.18 to 1.20**; the outboard-thickness lever reaches **1.2407 to 1.2545** at 65 to 80 cm; and the
  advanced multi-lever stack reaches **1.419**.
- **Self-sufficiency resolved in three dimensions, gate BR-L1-A5.** In the as-drawn three-dimensional CAD geometry
  the net TBR is **1.12** (single null) and **1.07** (double null), both above the **1.05** self-sufficiency bar,
  with coverage folded in rather than assumed. The reference neutron economy is the additive ledger net TBR
  **1.0258** = inboard **0.2299** + outboard **0.7960**, boundary leakage **0.12064**, (n,2n)/source **0.0339**,
  nuclear heating **74.6 MW** of the 85.04 MW fusion power.
- **Breeder-form thermal-hydraulics, gate BR-SX-15.** A self-cooled liquid-lithium blanket passes thermally at a
  structure temperature of **516 degC** (a 34 degC margin) where an as-configured helium-cooled ceramic (HCPB) bed
  runs over-limit to **712 degC** against the **550 degC** RAFM limit.
- **The tritium barrier, gate BR-SX-03.** Pure lithium retains tritium about **6.7** orders of magnitude more
  strongly than tin and **4.6** orders more strongly than Pb-15.7Li, with a breakthrough buffer of about **7000 h**;
  candidate barrier coatings ladder Al2O3 (PRF about 1000) above Er2O3 (about 300) above TiC above TiN.
- **Robustness, gate BR-L2-A7c.** A lead-lithium (Pb-15.7Li) breeder transported head-to-head against the
  lithium-metal reference under identical geometry changes the net TBR by only **+0.004**: the ranking is set by
  geometry and cross-sections, not by a single library or breeder material.
- **The surplus law, gates BR-L1-A6, BR-OUT-1.** The per-unit surplus law S = (TBR - 1) x the burn rate
  **4.769 kg-T/fpy** ties every ratio to a tritium product and is exact on the register anchors (**1.6215** at TBR
  1.34; **3.8152** at TBR 1.80). The export set-points are net TBR **1.2097** for 1 kg-T/fpy and **1.4194** for 2
  kg-T/fpy; the bare recipe at net TBR 0.742 depletes a 2 kg inventory at **1.49 fpy**.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW.

## The honest finding
The single honest gate is the radial-budget trade and coverage qualification (HX-02). The dedicated multiplier layer
and the deeper-blanket points buy net TBR with radial space, which competes with the inboard centrepost shield; this
radial-budget trade is the one open engineering item. It is bounded, not open-ended, because self-sufficiency is
already met at net TBR 1.05 in the resolved three-dimensional geometry (1.12 single null, 1.07 double null) without
spending the full thickness lever, so the trade sets how much export headroom is affordable, not whether the breeder
breeds. The as-configured HCPB thermal verdict is a two-dimensional conjugate-heat-transfer result and not a full
thermomechanical qualification, and the liquid-lithium alternative inherits the magnetohydrodynamic pressure-drop and
corrosion questions common to all flowing-lithium blankets.

## Contents of this package
```
KFE-039_README.md             this file
KFE-039_CITATION.cff          machine-readable citation
KFE-039_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-039_RELATED.md            human-readable interlink index
KFE-039_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-039_REPRODUCE.md          environment + step-by-step re-run
KFE-039_DATA_DICTIONARY.md    field definitions for every data file
KFE-039_NOTICE.md             copyright + rights + no-competing-interests
KFE-039_LICENSE               Apache-2.0 (code / scripts)
KFE-039_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-039_CONTACT.md            public contact -> /contact
KFE-039_MANIFEST.txt          file list (generated)
KFE-039_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-039_public_anchors.json
data/     KFE-039_canonical_anchors.csv - KFE-039_ladder.csv - KFE-039_coverage.csv - KFE-039_breeder_form.csv - KFE-039_gates.csv/.json
figures/  KFE-039_fig1_ladder.{png,svg} - KFE-039_fig2_breeder_form.{png,svg} - KFE-039_fig3_coverage.{png,svg} - KFE-039_figures_index.csv
scripts/  KFE-039_make_figures.py - KFE-039_verify_canon.py - KFE-039_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-039_make_figures.py        # regenerate all three figures from data/
python3 KFE-039_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The heavy first-principles neutronics
ran on a GPU high-performance-computing campaign, with the reduced-order fuel-cycle integrations cross-checked on an
in-house verification node; no hardware model or vendor is named.

Contact: **https://www.kronosfusionenergy.com/contact**

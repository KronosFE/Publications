# KFE-021: The Greenwald-Fraction Density Limit and the Radiative Boundary

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.14.
DOI **10.5281/zenodo.24546809** (supersedes 10.5281/zenodo.22645947).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The density-axis map of the operating window of **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder. A power plant lives inside a bounded operating window, and the density limit is one of its walls. This
record poses the operating-window boundary as a formal feasibility problem, derives its four walls as explicit
inequalities, and maps where the frozen design point sits along the density axis, the axis governed by the density
limit, the radiative boundary and divertor detachment.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to
the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The Greenwald density, gate BR-L1-A2.** From the geometry alone (I_p 9.66 MA, a 0.48 m), n_GW = I_p/(pi a^2) =
  **1.33e21 m^-3**. The design point operates at a Greenwald fraction f_G **0.35** (line-averaged density
  n_e_bar 4.7e20 m^-3), a density headroom of a factor **~2.9** below the empirical limit.
- **The design point, gate BR-L1-A2.** The power balance closes at fusion gain **Q 3.076**, fusion power **85.04
  MW**, neutron power 67.79 MW, neutron source strength 3.009e19 /s, first-wall neutron loading 1.885 MW/m^2.
- **The fusion-gain window, gate KX-L1-A1.** On a nine-point corner grid the gain holds a window **Q 2.735-3.460**
  (P_fus 58.6-118.9 MW) with every physics gate green, enclosing the design point (at ~47% through the Q range).
- **The one-to-one invariant, gate BR-L1-A2.** At fixed geometry the neutron source strength and the first-wall
  loading trade one-for-one, so density is a smooth control lever: Q **3.865** at **0.967x** the reference wall
  loading (on-duty), not a cliff.
- **The high-density boundary, gates BR-L2-A21 / HX-14b / HX-14.** Edge-transport solves place seeded-detachment
  access near **0.6 n_GW** (divertor/upstream ratio n_t/n_u 31), reached with a **sub-one-percent** nitrogen seed
  that supplies the **~94%** radiated fraction holding the target heat flux within the plasma-facing-component
  limit. The target temperature collapses 14.4 -> 5.28 -> 1.05 eV across the UEDGE scan. Both ceilings, seeded
  detachment at 0.6 n_GW and the Greenwald limit at 1.0 n_GW, lie above the f_G 0.35 operating point.
- **The radiative-collapse floor, gate BR-L1-A2.** The complementary constraint that the core not be
  over-radiated is comfortably satisfied; the negative-triangularity edge screens impurities favourably.

## The honest finding
The sub-one-percent seed requirement and the 0.6 n_GW onset are cross-method-agreed across UEDGE, SD1D and the
analytic Lengyel model. The one open computational item (gate BR-L2-A21-FF) is the edge-code fidelity at the full
design parallel heat flux: the one-dimensional SD1D/Hermes-3 integrator was stiff at the full exhaust flux and was
run at an ITER-class throat, with the full-flux detachment confirmed by a self-written solver and the analytic
Lengyel model; the two-dimensional SOLPS-ITER solve for config-22021 is the named next fidelity step. It is a
refinement, not a gate, and does not overturn the central finding.

## Contents of this package
```
KFE-021_README.md             this file
KFE-021_CITATION.cff          machine-readable citation
KFE-021_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-021_RELATED.md            human-readable interlink index
KFE-021_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-021_REPRODUCE.md          environment + step-by-step re-run
KFE-021_DATA_DICTIONARY.md    field definitions for every data file
KFE-021_NOTICE.md             copyright + rights + no-competing-interests
KFE-021_LICENSE               Apache-2.0 (code / scripts)
KFE-021_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-021_CONTACT.md            public contact -> /contact
KFE-021_MANIFEST.txt          file list (generated)
KFE-021_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-021_public_anchors.json
data/     KFE-021_canonical_anchors.csv · KFE-021_density_axis.csv · KFE-021_gain_window.csv · KFE-021_edge_scan.csv · KFE-021_mission_points.csv · KFE-021_gates.csv/.json
figures/  KFE-021_fig1_density_axis.{png,svg} · KFE-021_fig2_gain_window.{png,svg} · KFE-021_fig3_target_te.{png,svg} · KFE-021_figures_index.csv
scripts/  KFE-021_make_figures.py · KFE-021_verify_canon.py · KFE-021_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-021_make_figures.py        # regenerate all three figures from data/
python3 KFE-021_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The computationally dominant
first-principles runs ran on a GPU high-performance-computing campaign; the reduced-order corner grid and
mission-point scans were run and cross-checked on an in-house verification node, with no hardware model or vendor
named.

Contact: **https://www.kronosfusionenergy.com/contact**

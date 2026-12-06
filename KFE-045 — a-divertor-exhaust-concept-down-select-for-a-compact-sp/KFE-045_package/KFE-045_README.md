# KFE-045: A Divertor-Exhaust Concept Down-Select for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.38.
DOI **10.5281/zenodo.24546854** (supersedes 10.5281/zenodo.22645933).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The concept down-select for the power exhaust of **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder. The exhaust of a compact, high-power-density spherical tokamak is a down-select before it is an engineering
problem: the parallel heat flux entering the scrape-off layer is two orders of magnitude above what an actively
cooled plasma-facing component can accept, and the resolution is a stack of levers rather than a single clever
geometry. This record states the governing scrape-off-layer transport, the geometric flux-expansion scalings, the
Lengyel impurity-radiation integral and the liquid-metal vapor-box evaporation limit as explicit equations, ranks
every advanced-divertor option by delivered target heat flux and detachment robustness, and states the selection: a
stacked solid-target divertor as the primary and a flowing-lithium vapor-box as the redundant closure.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The common upstream boundary, gate HX-14.** From a reduced two-point model with the Eich heat-flux width, the
  heat-flux width is **0.21 mm** and the parallel flux **27.4 GW/m2**, giving an unmitigated attached single-null
  target of **1370 MW/m2**, two orders of magnitude above the roughly 10 MW/m2 a CuCrZr monoblock accepts.
- **The geometric ladder, gates HX-14, BR-CX-02.** The Super-X cuts the attached target **8-fold** to **171 MW/m2**;
  the double null splits the residual a further **1.8-fold** (8.0 to **4.4 MW/m2** on the detached leg); and the
  running peak target flux falls through the cascade to **95 MW/m2** before any seeding.
- **The stacked Monte-Carlo closure, gate BR-SX-09.** At a fixed **0.5%** argon budget the N = **4000** Monte-Carlo
  closure probability is **0%** for Super-X alone, a marginal **52%** with the double null, and a robust **95%** once
  the snowflake near-null is stacked. The stacked detached target sits in the coolable band at or below **10 MW/m2**.
- **Cross-code detachment, gates HX-15, BR-L2-A21, HX-14b.** Three independent edge models agree a sub-1% seed
  detaches the leg: a Lengyel estimate (**0.8%** nitrogen at **94%** radiated, argon near **0.5%**), a UEDGE
  two-dimensional slab scan (target temperatures **14.4 / 5.3 / 1.05 eV**, compression n_t/n_u about **31**), and an
  SD1D/Hermes-3 one-dimensional solve (full detachment at **1.9 eV**).
- **The redundant liquid-metal path, gates HX-16, BR-SX-09.** A flowing-lithium vapor-box handles
  **2.8 / 4.9 / 6.7 MW/m2** at film speeds of **2 / 5 / 10 m/s** (handled flux scaling as the square root of speed)
  and caps the delivered surface load at **0.16 MW/m2**, orthogonal to impurity-seeded detachment. A static
  vapor-shield surface reaches **869 degC** at 8 MW/m2 and survives beyond 20 MW/m2.
- **The real-CAD margin, gate P3-CFD-02.** A real-CAD detachment thermofluid model holds the CuCrZr heat-sink
  interface to **278 degC** at the selected 0.5% argon detachment, a **72 degC** margin below the **350 degC** limit,
  where the attached off-design case is over-limit by **55 degC**.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5, delta
  -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW.

## The honest finding
The single honest gate is the confirming two-dimensional edge solve (BR-L2-A11b-s3). The stacked-detachment closure
probabilities come from reduced and one-dimensional edge models plus a Monte-Carlo stack, cross-checked by a
two-dimensional slab scan and a real-CAD thermofluid model; the confirming measurement is a full two-dimensional
SOLPS-ITER solve on the breeder equilibrium, and it is in build. The solver has been compiled from source and
configured on the frozen breeder equilibrium and meshed, but the two-dimensional solve remains grid-topology-blocked
and has not yet returned a detachment number, and nothing is fabricated in its place. That solve refines the seeding
budget and the peak-flux ladder to converged two-dimensional fidelity; it does not gate the selection, which is
already backed by three-method detachment agreement, a real-CAD model holding the copper interface at 278 degC, and
an independent radiation-free liquid-metal closure. The X-point-target arbiter is a second queued two-dimensional
item (BR-CX-24).

## Contents of this package
```
KFE-045_README.md             this file
KFE-045_CITATION.cff          machine-readable citation
KFE-045_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-045_RELATED.md            human-readable interlink index
KFE-045_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-045_REPRODUCE.md          environment + step-by-step re-run
KFE-045_DATA_DICTIONARY.md    field definitions for every data file
KFE-045_NOTICE.md             copyright + rights + no-competing-interests
KFE-045_LICENSE               Apache-2.0 (code / scripts)
KFE-045_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-045_CONTACT.md            public contact -> /contact
KFE-045_MANIFEST.txt          file list (generated)
KFE-045_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-045_public_anchors.json
data/     KFE-045_canonical_anchors.csv - KFE-045_heatflux_ladder.csv - KFE-045_cascade_closure.csv - KFE-045_flowing_li.csv - KFE-045_gates.csv/.json
figures/  KFE-045_fig1_heatflux_ladder.{png,svg} - KFE-045_fig2_cascade_closure.{png,svg} - KFE-045_fig3_flowing_li.{png,svg} - KFE-045_figures_index.csv
scripts/  KFE-045_make_figures.py - KFE-045_verify_canon.py - KFE-045_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-045_make_figures.py        # regenerate all three figures from data/
python3 KFE-045_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The heavy first-principles and
Monte-Carlo work ran on a GPU high-performance-computing campaign, with the reduced-order and analytic arbiters
cross-checked on an in-house high-performance node; no hardware model or vendor is named.

Contact: **https://www.kronosfusionenergy.com/contact**

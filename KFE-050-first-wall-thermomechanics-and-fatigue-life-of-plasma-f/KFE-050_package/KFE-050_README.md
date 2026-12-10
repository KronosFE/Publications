# KFE-050: First-Wall Thermomechanics and Fatigue Life of Plasma-Facing Components

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.43.
DOI **10.5281/zenodo.24546859** (supersedes 10.5281/zenodo.22645850).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The thermomechanics-and-fatigue account for the first wall and plasma-facing components (PFCs) of **Hyperion**, the compact
negative-triangularity spherical-tokamak breeder. The PFCs live inside a 14 MeV neutron field, a cyclic surface heat load, and a
demount-remate maintenance duty at once; the engineering question is not whether the wall is loaded but which mechanism sets its
life. This record poses the coupled conjugate-heat-transfer, thermoelastic, radiation-damage and fatigue problem at the frozen
85.04 MW design point, solves each candidate failure mode from its governing equations, and places the resulting margins on one
comparable scale. The central finding is clean: every mechanical and materials mode carries margin, and the single design driver
is bulk neutron displacement damage, which sets a plannable, scheduled-replacement cadence rather than a thermomechanical failure.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the frozen v1
deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The thermomechanics, gate BR-SX-15.** The self-cooled lithium first wall runs at a peak reduced-activation
  ferritic-martensitic (RAFM) structural temperature of **516 C** at the armour-structure interface, a **34 C** margin to the
  **550 C** limit (94% of the limit, the tightest thermomechanical mode), provided the coolant channel is held to **<= 6 mm**
  depth at **<= 15 mm** pitch; the implied lithium coolant temperature is about **409 C**. A helium-cooled HCPB configuration
  overruns to **712 C** and is rejected. The divertor, a distinct component, is CuCrZr-limited and coolable to **5 to 10 MW/m2**.
- **The fatigue, gate QS-12.** The cumulative Palmgren-Miner damage from pulsed thermal cycling is **3e-6**, orders of magnitude
  below the unity failure criterion; the demountable magnet joint, the most-cycled structural interface, has a fatigue life of
  **1.09e6 cycles**, **5434x** the 200-mate design duty. Operation is not fatigue-limited.
- **The swelling, gate BR-L2-A26.** Helium-bubble rate theory closed by a van der Waals equation of state gives swelling of
  **0.024%** per full-power year for the tungsten plasma-facing surface and **0.017%** for the Fe-9Cr structure, more than an
  order of magnitude below the **1 to 5%** PFC tolerance (He co-production about **12 appm/dpa**, **226 appm/fpy**; frozen
  microstructure N_b = **2.3e23 m^-3**, r_b = **0.63 nm**). Even at ten full-power years the tungsten surface reaches only 0.24%.
- **The erosion, gate AG-CX-27.** The tungsten sputter recession from the Bohdansky threshold yield is **0.1 to 0.3 mm/yr** at the
  nominal sub-500 eV negative-triangularity edge; edge-energy control is the governing lever, and net erosion is mitigated by
  prompt local redeposition.
- **The binding mode, gate BR-L1-A13.** Of the six candidate modes, only bulk neutron displacement damage reaches its budget: the
  first wall accumulates **18.85 dpa/fpy** at the 1.885 MW/m2 wall load, reaching a replacement-class budget of order **20 dpa**
  in about one full-power year. The displacement rate is near-linear in the wall loading (about 10 dpa MW^-1 m^2 fpy^-1); the NRT
  references at 15 keV are 108.8 (Fe-9Cr) and 52.7 (W), with an arc-dpa surviving-defect efficiency of about one third.
- **Design point, gate BR-L1-A13.** P_fus 85.04 MW, Q 3.076, I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio
  2.5, delta -0.30, kappa 2.0; neutron power 67.79 MW at a first-wall wall load of 1.885 MW/m2.
- **The binding ordering.** Five independent solvers evaluate the five time-to-failure arguments on one frozen design point, and no
  mode borrows another's result; the lifetime minimum t_life = min{t_dpa, t_swell, t_fatigue, t_thermal, t_ero} is realised by the
  displacement mode by computation, not by assumption. The wall is displacement-limited.

## The honest findings
1. **High-fidelity swelling arbiter (gate BR-L2-A26).** The helium-swelling values use a reduced zero-dimensional van der Waals
   rate-theory model. The named confirming calculation is a high-fidelity cluster-dynamics arbiter (Xolotl-class) that resolves the
   full bubble-size distribution and its temperature dependence. The reduced model and an independent kinetic-Monte-Carlo model
   agree on nanometre bubbles and sub-percent swelling, so the design conclusion is not expected to move.
2. **Full three-dimensional thermomechanical pass (gate BR-SX-15).** The reported 516 C temperature profile is a one-dimensional
   heat-path reduction whose peak value is pinned to the two-dimensional conjugate-heat-transfer anchor; a full three-dimensional
   thermomechanical pass on the as-built vacuum-vessel heat path is the designated next step and does not change which mode binds.

## Contents of this package
```
KFE-050_README.md             this file
KFE-050_CITATION.cff          machine-readable citation
KFE-050_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-050_RELATED.md            human-readable interlink index
KFE-050_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-050_REPRODUCE.md          environment + step-by-step re-run
KFE-050_DATA_DICTIONARY.md    field definitions for every data file
KFE-050_NOTICE.md             copyright + rights + no-competing-interests
KFE-050_LICENSE               Apache-2.0 (code / scripts)
KFE-050_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-050_CONTACT.md            public contact -> /contact
KFE-050_MANIFEST.txt          file list (generated)
KFE-050_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-050_public_anchors.json
data/     KFE-050_canonical_anchors.csv - KFE-050_margins.csv - KFE-050_channel_map.csv - KFE-050_fatigue.csv - KFE-050_gates.csv/.json
figures/  KFE-050_fig1_margins.{png,svg} - KFE-050_fig2_thermal.{png,svg} - KFE-050_fig3_fatigue.{png,svg} - KFE-050_figures_index.csv
scripts/  KFE-050_make_figures.py - KFE-050_verify_canon.py - KFE-050_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-050_make_figures.py        # regenerate all three figures from data/
python3 KFE-050_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or review
meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate serial; the serials resolve in the
Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and economics is reported separately and is not
part of this deposit. The Monte-Carlo and molecular-dynamics stages ran on a GPU high-performance-computing campaign; the
finite-element and rate-theory stages were evaluated on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**

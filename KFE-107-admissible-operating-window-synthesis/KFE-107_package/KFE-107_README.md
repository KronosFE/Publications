# KFE-107: Lifetime-Constrained Operating-Window Synthesis for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.100.
DOI **10.5281/zenodo.24546951** (supersedes 10.5281/zenodo.22645799).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A systems and constraint-synthesis result for the **Hyperion** breeder: it names the box the operating point lives
in, and which gates define it. A breeder's operating point is not chosen freely; it is boxed in by competing mission
and lifetime constraints, and the shape of that box, its floors, its ceilings, and which of them actually bind, is a
design result in its own right. This record derives two frozen findings as governing equations rather than asserting
them.

1. **A strict source-strength / centrepost-life invariance.** Because the first-wall load and the centrepost
   fast-neutron flux are driven by the same 14 MeV source, the neutron source strength and the centrepost life obey a
   fixed per-cartridge neutron budget. There is **no free operating-point gain**: buying more source strength always
   spends centrepost life in a fixed ratio, and the swap cadence rises linearly with source strength.
2. **The admissible plasma-current window as a coupled floor/ceiling feasibility problem**, recast as a
   control-barrier-certified safe set so the operating point is not only designed but guaranteed to be held.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The source-strength / centrepost-life invariance, gate BR-L1-A2.** The 14 MeV neutron source strength scales as
  the square of the plasma current along a fixed-shape locus; at the frozen design point it is **3.009e19 n s^-1**,
  giving a neutron power **67.8 MW** and a fusion power **85.04 MW**. The wall load and the source strength trade
  one-for-one across the operating plane to within a 1.5 percent reproduction band, and the centrepost life follows the
  reciprocal of the source strength: **0.21 fpy** at the design source strength (a swap cadence of about
  **4.9 fpy^-1**), lengthening to **0.46 fpy** at the reduced mid-current source strength.
- **The frozen design point, gate BR-L1-A7.** Plasma current **9.656 MA**, gain Q **3.076**, fusion power
  **85.04 MW**, first-wall load **1.885 MW m^-2**, first-wall damage rate **18.85 dpa fpy^-1**, major radius
  **1.20 m**, aspect ratio **2.5**, elongation **2.0**, negative triangularity **-0.30**, on-axis field **8 T**,
  centrepost peak field **16.84 T**.
- **The admissible current window, gate KX-L1-A21.** The window is the intersection of the gate constraints,
  **[8.779, 9.656] MA**. The floor **8.779 MA** is the q95 / ideal-MHD edge (q95 = 3.3 of the validated band), mapped from the q95 = 3.0 reference at the design current (8.779 = 3.0 x 9.656 / 3.3; at the design q95 = 2.90 the same bound would sit near 8.49 MA); the
  ceiling **9.656 MA** is set by the centrepost fluence (18.85 dpa fpy^-1); the ideal-kink edge (q95 = 2.7) maps to about 10.7 MA and does not bind.
  The design current sits at that ceiling: the machine is deliberately run as hard as the consumable centrepost allows.
- **The free-boundary equilibrium, gate BR-L1-A12.** The free-boundary Grad-Shafranov solve returns q95 **2.90** and
  normalised beta **2.13** at the design current.
- **The shield lever, gate BR-L1-A13b.** An inboard tungsten-carbide shield from 0 to 45 cm drives the centrepost fast
  fluence from 2.9e25 to 1.7e23 m^-2 fpy^-1 and lifts the centrepost life from **0.003** to **0.58 fpy**, with the
  allowable-fluence crossing near 1e23 m^-2 setting the swap trigger.
- **Tritium startup is non-binding, gate KX-L1-A21.** Net tritium production clears the **1.87 kg yr^-1** startup
  requirement everywhere in the window, at **3.17 kg yr^-1** at the window floor, a **1.70x** margin; it would bind
  only near **6.1 MA**, well below the window.

## The honest gate
One honest gate bounds the ceiling. The fluence ceiling is set by the inboard-shield thickness, and the current design
carries an about 2 cm centrepost radial-budget overrun (BR-SX-16): the space booked for shield, conductor and structure
exceeds the available inboard radius, and reconciling it will move the allowable fluence and hence the exact position of
the ceiling. The reconciliation is a registered work item carried in the swap-logistics companion. Two secondary items
are noted for completeness: the n=1 external-kink margin is a reduced metric awaiting a full DCON/MARS eigenvalue solve
(BR-L2-A19), and the 1.70x tritium margin is quoted at the design blanket recipe. None changes the qualitative
synthesis: the invariance, the binding set, and the design point at the ceiling.

## Contents of this package
```
KFE-107_README.md             this file
KFE-107_CITATION.cff          machine-readable citation
KFE-107_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-107_RELATED.md            human-readable interlink index
KFE-107_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-107_REPRODUCE.md          environment + step-by-step re-run
KFE-107_DATA_DICTIONARY.md    field definitions for every data file
KFE-107_NOTICE.md             copyright + rights + no-competing-interests
KFE-107_LICENSE               Apache-2.0 (code / scripts)
KFE-107_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-107_CONTACT.md            public contact -> /contact
KFE-107_MANIFEST.txt          file list (generated)
KFE-107_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-107_public_anchors.json
data/     KFE-107_canonical_anchors.csv · KFE-107_invariance.csv · KFE-107_window.csv · KFE-107_shield.csv · KFE-107_tritium.csv · KFE-107_gates.csv/.json
figures/  KFE-107_fig1_invariance.{png,svg} · KFE-107_fig2_window.{png,svg} · KFE-107_fig3_shield.{png,svg} · KFE-107_figures_index.csv
scripts/  KFE-107_make_figures.py · KFE-107_verify_canon.py · KFE-107_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-107_make_figures.py        # regenerate all three figures from data/
python3 KFE-107_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is a 14 MeV
neutron source with a fuel mission and no net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine.
The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct throughout; no breeder window
borrows a plug-coil number. The reduced-order power balance, neutronics, free-boundary equilibrium and gyrokinetic
transport solves ran on a GPU high-performance-computing campaign; no hardware model or vendor is named, and no
compute-cost information is part of this record. Economics, siting and service-level content are reported separately and
are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

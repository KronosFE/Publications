# KFE-109: Balance of Plant for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.102.
DOI **10.5281/zenodo.24546956** (supersedes 10.5281/zenodo.22645901).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The balance of plant (BOP) of the **Hyperion** breeder, treated as a coupled thermal, fluid, cryogenic and vacuum
system and reduced to governing equations, a numerical formulation, and a demonstrated design envelope. A fusion core
produces power only in the abstract until the balance of plant removes the heat, converts it, and holds the machine in
its operating state; beneath the whole device sit the cryogenic and vacuum services that keep the cold mass
superconducting and the chamber evacuated. This record closes the thermal balance at the ratified operating point,
proves the passive decay-heat case with an explicit transient model, separates the two distinct high-field magnets that
set the cryogenic load, and hands a real-time control backbone a demonstrated envelope with testable acceptance gates.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Thermal balance, gate BR-L1-A9.** The 85.04 MW fusion power splits into 67.79 MW of neutrons and 17.25 MW of
  charged particles; blanket energy multiplication **M_n 1.15** raises it to a blanket thermal power of **95.2 MW**,
  removed by **91.7 kg s^-1** of helium at a **200 K** rise (inlet volumetric flow about **14.8 m^3 s^-1** at 8 MPa).
- **Passive decay-heat rejection, gate BR-L1-A9 (the decisive result).** Decay heat falls as **t^-0.203** from about
  **0.95 MW** at one second to about **95 kW** at one day; a Stefan-Boltzmann balance over the compact plasma-facing
  area (**36 m^2**, emissivity **0.5**) rejects those levels at wall temperatures of about **711 C** and about
  **290 C**, below the sub-damage ceiling of about **710 C**, with no forced cooling required for survival. The
  finite-thermal-mass walk-away transient sits far below the quasi-static bound.
- **The two distinct magnets, gate KX-L1-A15.** The breeder centrepost governs at **16.84 T** (temperature margin
  **49.5 K**, load fraction **0.27**); the burner plug coil of the separate burner product is a distinct, higher-field
  magnet at **26.49 T** (margin **37.1 K**, load fraction **0.43**). The two are never conflated.
- **The 4.5 K refrigeration penalty, gate BR-L1-A9.** Holding the cold mass at 4.5 K costs about **65.7 W** per watt
  lifted ideally and about **219 W** per watt for a real plant at 30% of Carnot, so minimising the cold-mass load is the
  governing cryogenic objective.
- **Vacuum and conversion, gate BR-L1-A9.** The pump-down reaches an outgassing-limited base near **1e-7 Pa**; the
  breeder thermal cycle lies in the mid-30% range (recuperated He Brayton, about 0.6 of Carnot) and the burner direct
  energy converter reaches a plant efficiency of **0.49** (module **0.70**), available because its neutron fraction is
  small (**5.44%**).
- **The cryo-vacuum control backbone, gates KFE-CF-SH-120 / 122 / 123 / 125.** A load-balancer, a refrigeration-COP
  optimiser, a vacuum-pumping scheduler and an effectiveness-NTU fouling monitor, each built to the demonstrated
  envelope and gated by one common criterion.

## The honest gate
One assumption bounds the decay-heat claim. The **M_n 1.15** blanket energy multiplication and the two-anchor
power-law decay curve are balance-of-plant-level surrogates for a full, isotope-resolved activation-inventory
calculation (FISPACT-II class) on the as-built material inventory. A dedicated activation-inventory study is the honest
next step; it is expected to refine the shape of the decay-heat curve without overturning the passive-rejection
conclusion, which already carries conservative-area margin (the compact plasma-facing area only) and a
finite-thermal-mass transient well below the quasi-static bound.

## Contents of this package
```
KFE-109_README.md             this file
KFE-109_CITATION.cff          machine-readable citation
KFE-109_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-109_RELATED.md            human-readable interlink index
KFE-109_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-109_REPRODUCE.md          environment + step-by-step re-run
KFE-109_DATA_DICTIONARY.md    field definitions for every data file
KFE-109_NOTICE.md             copyright + rights + no-competing-interests
KFE-109_LICENSE               Apache-2.0 (code / scripts)
KFE-109_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-109_CONTACT.md            public contact -> /contact
KFE-109_MANIFEST.txt          file list (generated)
KFE-109_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-109_public_anchors.json
data/     KFE-109_canonical_anchors.csv - KFE-109_power.csv - KFE-109_decay.csv - KFE-109_penalty.csv - KFE-109_magnets.csv - KFE-109_vacuum.csv - KFE-109_conversion.csv - KFE-109_gates.csv/.json
figures/  KFE-109_fig1_power.{png,svg} - KFE-109_fig2_decay.{png,svg} - KFE-109_fig3_cryo.{png,svg} - KFE-109_figures_index.csv
scripts/  KFE-109_make_figures.py - KFE-109_verify_canon.py - KFE-109_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-109_make_figures.py        # regenerate all three figures from data/
python3 KFE-109_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is the
machine this balance of plant serves, with a fuel mission and no net-electricity claim; the burner (Aegis and
MetroVolt) is a separate machine. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct
throughout. The transport and sweep solves ran on a GPU high-performance-computing campaign, with the protective loops
on an in-house digital-twin node; no hardware model or vendor is named, and no compute-cost information is part of this
record. Economics, siting and service-level content are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

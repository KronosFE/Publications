# KFE-040: The Tritium Breeding Ladder for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.33.
DOI **10.5281/zenodo.24546844** (supersedes 10.5281/zenodo.22645746).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The fuel-cycle anchor for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder. A fusion
breeder's product is tritium, and its credibility rests on an honest mass balance rather than a single optimistic
breeding number. This record writes the tritium fuel cycle as a coupled inventory problem and reduces it to three
quantities: the per-unit burn rate fixed by the fusion power, the surplus law S = (TBR - 1) times that burn rate, and
a self-sufficiency condition set by losses, inventory decay and the doubling seed. It then places the breeding on a
confirmed ladder of three-dimensional Monte-Carlo neutronics design points and carries the surplus through to the
start-up inventory, the doubling time and the fleet aggregation, so that the difference between a per-unit claim and a
fleet claim is unambiguous.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Burn rate, gate BR-L1-A6.** The per-unit burn rate is Lambda_T = P_fus / E_DT = **4.769 kg-T/fpy**, fixed by the
  fusion power alone (D-T reaction rate 3.02e19 per second at 85.04 MW; E_DT 17.59 MeV). The burn rate is not a design
  lever; the breeding ratio is, and it enters only through the surplus.
- **The surplus law, gate BR-L1-A6.** S = (TBR - 1) Lambda_T is exact on the toolkit checks: **1.6215 kg-T/yr** at
  TBR 1.34 and **3.8152 kg-T/yr** at TBR 1.80.
- **The confirmed breeding ladder, gate BR-L2-A7.** Three-dimensional OpenMC neutronics on ENDF/B-VIII.0 place net
  TBR at **1.062** (literal frozen recipe, surplus 0.30 kg-T/yr), **1.190** (a dedicated 5 cm solid-beryllium
  multiplier, 0.91) and **1.419** (void-reduced advanced blanket, about 2.0). The advanced rung is the confirmed
  per-unit ceiling across **twelve** blanket configurations; above it the ST centrepost caps the inboard coverage.
- **The required breeding ratio, gate BR-L1-A8.** Losses, reserve decay, the doubling seed and a nuclear-data margin
  give a required TBR of **1.28** for a fleet-growing plant and **1.08** for a self-sustaining one. The literal recipe
  is below break-even, the solid-beryllium rung self-sustains, the advanced rung grows a fleet.
- **Start-up and doubling, gates BR-L1-A6 and BR-OUT-1.** The start-up charge I_start = Lambda_T tau_eff is
  **2.38 / 4.77 / 9.54 kg-T** for effective fill times of 0.5 / 1 / 2 yr; the reference I_0 is 4.77 kg-T. The fleet
  doubling time T2 = I_0 ln2 / S is **11.2 / 3.6 / 1.7 yr** across the ladder (linear 16.1 / 5.3 / 2.4).
- **The no-go, gate BR-L1-A8.** Below unity the fuel cycle is a net consumer: at net TBR **0.742** a 2 kg-T reserve is
  exhausted in **1.49 fpy**.
- **Per unit versus fleet, gate BR-OUT-1.** The per-unit ceiling is about 2.0 kg-T/yr, so a national-scale
  **4 kg-T/yr** tritium supply is a fleet property, two advanced units or four to five solid-beryllium units, never a
  single-unit claim. Banked surplus matures to about **0.9 kg-T/yr** of helium-3 per unit (BR-OUT-2).
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW; 14 MeV neutron power 67.79 MW; design configuration config-22021.

## The honest finding
The single honest gate (H-G1) is build-and-qualify. The advanced-blanket ceiling of net TBR 1.42 requires that
blanket, the void-reduced breeder with a solid-beryllium multiplier and a steel reflector, to be built and qualified,
not merely computed. And the standing in-vessel inventory that sets the tritium safety basis is computed by the
accountancy and safety companions, and flagged here rather than asserted, because it is not carried as a canonical
anchor in this paper. No single unit is claimed to meet a national tritium supply on its own.

## Contents of this package
```
KFE-040_README.md             this file
KFE-040_CITATION.cff          machine-readable citation
KFE-040_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-040_RELATED.md            human-readable interlink index
KFE-040_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-040_REPRODUCE.md          environment + step-by-step re-run
KFE-040_DATA_DICTIONARY.md    field definitions for every data file
KFE-040_NOTICE.md             copyright + rights + no-competing-interests
KFE-040_LICENSE               Apache-2.0 (code / scripts)
KFE-040_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-040_CONTACT.md            public contact -> /contact
KFE-040_MANIFEST.txt          file list (generated)
KFE-040_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-040_public_anchors.json
data/     KFE-040_canonical_anchors.csv · KFE-040_ladder.csv · KFE-040_doubling.csv · KFE-040_fleet.csv · KFE-040_gates.csv/.json
figures/  KFE-040_fig1_ladder.{png,svg} · KFE-040_fig2_doubling.{png,svg} · KFE-040_fig3_fleet.{png,svg} · KFE-040_figures_index.csv
scripts/  KFE-040_make_figures.py · KFE-040_verify_canon.py · KFE-040_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-040_make_figures.py        # regenerate all three figures from data/
python3 KFE-040_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim,
and economics is reported separately and is not part of this deposit. The heavy first-principles neutronics ran on a
GPU high-performance-computing campaign, with the reduced-order fuel-cycle integrations cross-checked on an in-house
verification node; no hardware model or vendor is named.

Contact: **https://www.kronosfusionenergy.com/contact**

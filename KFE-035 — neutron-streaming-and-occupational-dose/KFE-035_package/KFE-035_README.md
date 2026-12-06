# KFE-035: Neutron Streaming, Duct and Port Penetrations, and Occupational Dose Around a 14 MeV Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.28.
DOI **10.5281/zenodo.24546835** (supersedes 10.5281/zenodo.22645842).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The third-leg neutron account for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder. Every
penetration through the shield is at once a leak in the neutron account and a source of occupational dose: the ducts
that admit heating beams, diagnostics and direct-conversion hardware also let 14 MeV neutrons stream past the
blanket along an unattenuated line of sight, draining the tritium budget and activating the structure a maintainer
must later approach. This record closes that account in three dimensions on CAD-faithful geometry, from the streaming
penetration through the activation to the maintainer's dose: the duct-streaming law and its mitigations, the port
penalty on tritium breeding, and the rigorous-two-step (R2S) shutdown dose and waste class.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The closed neutron balance, gates BR-OUT-3 / BR-L1-A5.** A 14 MeV source of **3.009x10^19 per second** carrying
  **67.8 MW** drives a 1.2x10^8-history transport that closes with a global leakage fraction of **0.121**, a
  first-wall fast flux of **7.0x10^14 n/cm^2/s**, and **74.6 MW** of first-wall and blanket nuclear heating. The
  photon-channel companion separates 3.12 MW of bremsstrahlung and 1.55 MW of synchrotron radiation (KX-L1-A3).
- **Breeding across fidelity and the port penalty, gates BR-L2-A22 / BR-L2-A7b / BV-05B.** The net TBR runs from
  **1.014 +/- 0.004** on CAD-faithful DAGMC geometry, through about **1.15-1.20** in the realistic arbiter, to
  **1.12** single-null / **1.07** double-null with real ports and penetrations, both above the **1.05** design floor.
- **The port budget and the streaming law, gate BOM-06.** Port demand is **0.720 m^2** against a **0.719 m^2** budget
  (neutral-beam injection 67%). The line-of-sight transmission falls only as a^2/L^2; a dog-leg that breaks the line
  of sight suppresses it by the small fast-neutron albedo squared, of order 10^2-10^3, so the breeding penalty of the
  penetrated area is held to **-0.4%** with a dog-leg plus a 40 cm inboard shield.
- **The tungsten penetration plug, register.** In the widest (1.0 m) straight end duct, which cannot be bent, a
  tungsten plug returns **0.15x** the open-duct dose, a **6.5x** reduction (about 1.9 mean free paths after the
  buildup correction), with a reference e-fold of 0.16 m behind it.
- **Activation, decay heat, and waste class, gate BR-L2-A23.** The first-wall specific activity is **2.64x10^14 Bq/kg**
  at shutdown, falling to **7.13x10^13** at one year; decay heat falls from **56.0** to **1.22 W/kg**; the 10 CFR 61
  Class-C index stays **<= 2.6x10^-3** in both zones at all cooling times, driven by C-14. The structure is low-level
  waste, nothing greater-than-Class-C; tritium management, not activation, sets the handling class.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW.

## The honest finding
The single item still to be closed at full fidelity is the **location-specific occupational dose rate at each named
maintenance position**, the final dose rate at every workstation. It is the staged product of the same DAGMC/OpenMC
photon-transport step on the built layout, computed on the identical geometry and source term reported here; what
remains is to enumerate the receptor positions of the final maintenance plan and tabulate the per-position rates. No
new physics or code is required, only the frozen layout. We report it as an open gate rather than a solved number.

## Contents of this package
```
KFE-035_README.md             this file
KFE-035_CITATION.cff          machine-readable citation
KFE-035_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-035_RELATED.md            human-readable interlink index
KFE-035_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-035_REPRODUCE.md          environment + step-by-step re-run
KFE-035_DATA_DICTIONARY.md    field definitions for every data file
KFE-035_NOTICE.md             copyright + rights + no-competing-interests
KFE-035_LICENSE               Apache-2.0 (code / scripts)
KFE-035_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-035_CONTACT.md            public contact -> /contact
KFE-035_MANIFEST.txt          file list (generated)
KFE-035_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-035_public_anchors.json
data/     KFE-035_canonical_anchors.csv - KFE-035_balance.csv - KFE-035_tbr.csv - KFE-035_ports.csv - KFE-035_streaming.csv - KFE-035_activation.csv - KFE-035_gates.csv/.json
figures/  KFE-035_fig1_tbr.{png,svg} - KFE-035_fig2_streaming.{png,svg} - KFE-035_fig3_activation.{png,svg} - KFE-035_figures_index.csv
scripts/  KFE-035_make_figures.py - KFE-035_verify_canon.py - KFE-035_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-035_make_figures.py        # regenerate all three figures from data/
python3 KFE-035_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim,
and economics is reported separately and is not part of this deposit. The three-dimensional transport ran on a GPU
high-performance-computing campaign; the analytic streaming model and the CAD build were supported on an in-house
verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**

# KFE-043: A Neutronics and Activation Digital Twin with Rigorous-Two-Step Shutdown-Dose Mapping

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.36.
DOI **10.5281/zenodo.24546851** (supersedes 10.5281/zenodo.22645878).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A neutronics-and-activation digital twin for **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder. The 14.1 MeV fusion neutron sets a compact breeder's tritium breeding, displacement damage, activation
inventory and shutdown dose at once, and all four move with the operating point, which is why they belong in a
single tracked, verified object rather than four static reports. The twin stands on two demonstrated legs joined by
the rigorous-two-step (R2S) loop: a CAD-faithful STEP to DAGMC to OpenMC transport chain, and a transport-driven
ALARA activation solution.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The transport chain is volume-exact, serial BR-L2-A22.** On the torus-shell verification solid the faceted
  geometry reproduces the analytic breeder volume to a ratio of **1.000000**, exact to seven digits, and returns
  physically sensible verification-shell tallies: a tritium production of **1.0145 plus or minus 0.0039** per source
  neutron, a nuclear heating of **12.63 MeV** per source neutron, and a leakage fraction of **0.1505 plus or minus
  0.0013**. These are consistent with the full-model transport balance (leakage **0.121**, breeding ratio 1.026,
  wall fast flux 7.0e14 per cm2 per s, nuclear heating 74.6 MW at 1.2e8 histories, serial BR-L1-A5).
- **The tallied neutron field, serial BR-L2-A23.** A 175-group VITAMIN-J spectrum tallied in the as-built model gives
  a first-wall flux of **5.63e14** per cm2 per s with **17.1%** above 10 MeV and a breeder-zone flux of **1.30e14**,
  an inboard attenuation factor of about **4.3**.
- **The activation inventory, serial BR-L2-A23.** Transport-driven ALARA over one full-power year gives first-wall
  decay heat falling from **56.0** to **1.22** W/kg over the first year and to 2.4e-8 W/kg at a century, and
  breeder-zone decay heat from 29.2 to 0.20 to 2.1e-4 W/kg on the same schedule. First-wall specific activity falls
  from 2.64e14 through 7.13e13 to 2.70e7 Bq/kg, below the 1e8 Bq/kg clearance-scale guide within decades.
- **The waste-class verdict, serial BR-L2-A23.** The 10 CFR 61.55 Class-C waste-disposal-rating index stays at or
  below **2.6e-3** in every zone at every cooling time (first wall 1.5e-5, breeder zone 2.6e-3), two to three orders
  of magnitude inside the index-1 boundary: low-level waste at discharge, nothing greater-than-Class-C.
- **The twin's maturity gate, serial BR-L2-A23.** The live surrogate holds authority only while its tracked indices
  stay within **5%** of a reference OpenMC calculation, abstaining to a conservative deterministic floor otherwise;
  the same maturity gate the four-twin control architecture applies.
- **Design point, serial BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW; a 14.1 MeV plasma source normalised to P_fus / E_DT = 3.02e19
  n/s, with every extensive result reported per source neutron or per unit mass.

## The honest finding
The demonstrated activation inventory uses a **truncated sample cross-section library**, restricted to atomic number
at most 30, so the first-decade first-wall inventory is a **conservative lower bound** until the full library folds in
the high-atomic-number transmutation channels of the plasma-facing surface. The waste **classification** is far less
sensitive to this truncation than the absolute inventory: the Class-C margin is so large that the low-level,
non-greater-than-Class-C conclusion is robust to the missing high-atomic-number channels, which contribute
short-to-intermediate-lived activity rather than a long-lived Class-C driver. A second staged item is the second,
photon, transport step of the R2S loop, which completes the shutdown-dose map on the staged schedule; the activation
inventory and the photon source that drive it are demonstrated here. Both are reported openly, not buried.

## Contents of this package
```
KFE-043_README.md             this file
KFE-043_CITATION.cff          machine-readable citation
KFE-043_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-043_RELATED.md            human-readable interlink index
KFE-043_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-043_REPRODUCE.md          environment + step-by-step re-run
KFE-043_DATA_DICTIONARY.md    field definitions for every data file
KFE-043_NOTICE.md             copyright + rights + no-competing-interests
KFE-043_LICENSE               Apache-2.0 (code / scripts)
KFE-043_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-043_CONTACT.md            public contact -> /contact
KFE-043_MANIFEST.txt          file list (generated)
KFE-043_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-043_public_anchors.json
data/     KFE-043_canonical_anchors.csv - KFE-043_transport_chain.csv - KFE-043_flux_zones.csv - KFE-043_activation.csv - KFE-043_wdr.csv - KFE-043_nuclides.csv - KFE-043_gates.csv/.json
figures/  KFE-043_fig1_r2s_workflow.{png,svg} - KFE-043_fig2_decay_heat.{png,svg} - KFE-043_fig3_wdr.{png,svg} - KFE-043_figures_index.csv
scripts/  KFE-043_make_figures.py - KFE-043_verify_canon.py - KFE-043_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-043_make_figures.py        # regenerate all three figures from data/
python3 KFE-043_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim,
and economics is reported separately and is not part of this deposit. The centrepost of the breeder is a dedicated
radiation shield at 16.84 T, not a breeding region, and is a distinct magnet from the burner plug coil at 26.49 T.
The first-principles transport and activation ran on a GPU high-performance-computing campaign; the analytic and
cross-library checks were cross-checked on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**

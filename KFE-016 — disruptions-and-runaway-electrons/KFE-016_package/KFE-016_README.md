# KFE-016: Disruptions, Runaway-Electron Avalanche and Electromagnetic Loads in a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.9.
DOI **10.5281/zenodo.24546766** (supersedes 10.5281/zenodo.22645724).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The disruption, runaway-electron and electromagnetic-load assessment for **Hyperion**, the compact
negative-triangularity spherical-tokamak breeder. A high-current machine stores a large magnetic and thermal
energy in a small volume and can release it fast, so its disruption response is the first question a reviewer or
a regulator asks. This record formalizes the problem for the frozen design point and solves it with a hierarchy
of reduced-order models anchored on a NIMROD-verified free-boundary equilibrium: the inductive current-quench
circuit, the Connor-Hastie and Aleynikov-Breizman runaway threshold fields, the Rosenbluth-Putvinski
close-collision avalanche, and the halo-current force balance. It then converts the physics into a binding
engineering requirement.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to
the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon, gate BR-L2-A10)
- **Frozen design point.** Plasma current I_p 9.66 MA (the NIMROD equilibrium reads 9.62 MA on the same g-file),
  fusion power 85.04 MW, Q 3.076, R_0 1.20 m, aspect ratio 2.5, minor radius 0.48 m, elongation 2.0,
  triangularity -0.30, on-axis field 8.0 T, centrepost peak field 16.84 T, internal inductance 1.40.
- **Stored energy.** Poloidal magnetic energy ~119 MJ and plasma thermal energy ~21 MJ, total ~140 MJ in a
  plasma volume ~10.9 m^3; magnetic energy dominates thermal by about six to one, which is why current-quench
  physics, not thermal-quench physics, sets the disruption design margin.
- **Current quench.** tau_CQ = L_p/R_p = **7-19 ms** for the plasma inductance L_p ~ 2.6 uH at a post-thermal-quench
  temperature of 5-10 eV; the fast end (7 ms) is the binding mitigation-trigger deadline.
- **Runaway drive.** The induced parallel field E_par ~ 345 V/m sits far above the Connor-Hastie critical field
  E_c ~ 0.31 V/m, so E_par/E_c ~ **1128** (and ~280 against the conservative radiative effective field). A
  milliampere seed amplifies through **20-39** close-collision avalanche e-foldings to a beam carrying of order
  **0.70 I_p ~ 6.8 MA**; the runaway hazard is graded severe.
- **Electromagnetic loads.** The halo-current fraction reaches **0.35 I_p ~ 3.38 MA**, which crossing the outboard
  toroidal field (~5 T) gives a representative line force of order 17 MN/m, the load basis the vacuum vessel and
  first wall must react.
- **The requirement.** Shattered-pellet (or equivalent massive-material) disruption mitigation is mandatory, with
  a trigger that fires inside the current-quench window. This is the baseline ITER approach, and the safe
  termination of multi-megaampere runaway beams has been demonstrated on JET.

## The honest finding
Gate BR-L2-A10 carries the verdict **estimated**, stated plainly. These are reduced-order estimates evaluated on a
NIMROD-verified free-boundary equilibrium, not a converged dynamic disruption simulation; in particular the
current-quench time is an inductance-over-resistance estimate on the verified equilibrium, not a NIMROD-simulated
quench. The direction is robust across every model at every fidelity, but the precise digits (the tau_CQ band, the
e-folding count, the halo peaking) are not final. The natural next step, named openly, is a converged
NIMROD / M3D-C1 dynamic disruption with a DREAM-class kinetic runaway module and a self-consistent VDE / halo
solve. The finding is not that the disruption risk is negligible; the opposite is the finding.

## Contents of this package
```
KFE-016_README.md             this file
KFE-016_CITATION.cff          machine-readable citation
KFE-016_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-016_RELATED.md            human-readable interlink index
KFE-016_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-016_REPRODUCE.md          environment + step-by-step re-run
KFE-016_DATA_DICTIONARY.md    field definitions for every data file
KFE-016_NOTICE.md             copyright + rights + no-competing-interests
KFE-016_LICENSE               Apache-2.0 (code / scripts)
KFE-016_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-016_CONTACT.md            public contact -> /contact
KFE-016_MANIFEST.txt          file list (generated)
KFE-016_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-016_public_anchors.json
data/     KFE-016_canonical_anchors.csv · KFE-016_cq_tau.csv · KFE-016_fields.csv · KFE-016_avalanche.csv · KFE-016_loads.csv · KFE-016_gates.csv/.json
figures/  KFE-016_fig1_cq.{png,svg} · KFE-016_fig2_runaway.{png,svg} · KFE-016_fig3_loads.{png,svg} · KFE-016_figures_index.csv
scripts/  KFE-016_make_figures.py · KFE-016_verify_canon.py · KFE-016_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-016_make_figures.py        # regenerate all three figures from data/
python3 KFE-016_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serial BR-L2-A10 resolves in the Physics De-Risking Register (KFE-001). The breeder makes no
net-electricity claim, and economics is reported separately and is not part of this deposit. The parameter-space
sweep and the reference equilibrium and runaway solves ran on a GPU high-performance-computing campaign, with the
reference equilibrium cross-checked on an in-house verification node; no hardware model or vendor is named and no
compute-cost figure is reported.

Contact: **https://www.kronosfusionenergy.com/contact**

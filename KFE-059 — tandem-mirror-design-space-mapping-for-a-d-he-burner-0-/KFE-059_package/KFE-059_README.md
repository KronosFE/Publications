# KFE-059: Tandem-Mirror Design-Space Mapping for a D–³He Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.52.
DOI **10.5281/zenodo.24546870** (supersedes 10.5281/zenodo.22645911).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The design-space map of **Aegis**, the D–³He tandem-mirror burner of the Kronos line (the same physics in a second
housing is the MetroVolt data-centre unit). A tandem mirror trades the closed field lines of a torus for an open,
linear geometry whose engineering gain is set not by confinement time alone but by the ambipolar potential a high-field
plug can hold. This record maps that design space with a zero-dimensional (0-D) power balance closed by a
Pastukhov-Fokker-Planck end-loss model, and answers the three questions a burner program must settle before it commits:
that net gain is a broad interior rather than a knife-edge, that the physical lever controlling the gain is identified
and ranked, and that the model is benchmarked against the one operating machine in its class with the residual physics
stated plainly.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Reference power balance, gate BU-L1-A1.** The 0-D balance closes at engineering gain **Q_E = 1.318** at fusion
  power **4298.5 MW**, of which the D–³He channel carries **3868.0 MW** and only **233.95 MW** (f_n **5.44%**) is
  carried by neutrons. The plug holds an ambipolar potential of **248.75 keV** (e phi_i/T_i **2.764**) at a plug
  density ratio of **16** behind a **26.49 T** plug coil, giving a plugged confinement time **tau_p 3.73 s** at an
  effective mirror ratio **4.61** (loss-cone half-angle **27.77 deg**). The reference power flow is gross output
  **3522.0 MWe** against recirculated input **2672.0 MWe**, for net **+850.0 MWe** at the 440 m reference unit.
- **Net-gain database, gate BU-L2-A2.** Scanning the density-temperature plane on a 5 by 5 grid, **all 25 of 25**
  feasible samples clear net gain Q_E > 1 over **Q_E 1.107 to 1.414**, with an ion-temperature ridge near 85 keV whose
  design-density value is **1.375**; the design point sits in the feasible interior.
- **Global uncertainty, gate KX-L1-A5-BU.** An independent 40,000-sample global Monte-Carlo returns **Q_E 1.317 plus
  or minus 0.14** with **P(Q_E > 1) = 1.0**: not one sample in forty thousand fails net gain.
- **Global sensitivity, gate HX-05.** A Saltelli-Sobol decomposition ranks the plug density ratio the leading
  first-order driver (**S1 = 0.41**), with central-cell beta carrying a large total-order index (**S_T = 0.87**)
  through interactions. The ranking follows analytically from the exponential Pastukhov dependence on the plug
  potential: the high-field plug is the pacing subsystem.
- **DEC efficiency ladder, gates BU-L1-A10, BU-SX-01.** Net electric gain requires a direct-conversion efficiency
  **eta_DEC >= 0.52**. The ladder runs from the frozen conservative anchor **0.49**, through the engineering floor
  **0.56** and the Moir-Barr design value **0.70** (adopted), to an ideal proton-only ceiling **0.85**.
- **One physics, two housings, gate AG-L1-A1.** The balance closes at **Q_E 1.309, +104.2 MWe** for the 55 m Aegis
  unit (P_fus **537.3 MW**) and **Q_E 1.318, +850.0 MWe** for the 440 m reference unit, net power scaling nearly
  linearly with length at a near-constant recirculation fraction of about 0.76.
- **WHAM benchmark, gate BU-L2-A3.** Against the Wisconsin HTS Axisymmetric Mirror the model reproduces the measured
  fields (central **0.828 T** modelled versus 0.86, vacuum mirror ratio **20.5** versus **19.8**), the kilovolt-class
  ambipolar potential, and the D-D neutron rate.

## The honest gate
One gate is carried openly. The plugged, net-gain branch has not been validated against a plugged-mirror measurement:
WHAM benchmarks only the **unplugged** regime (e phi_i/T_i 0.03 to 0.07, below the 0.5 plug threshold), so the
quantitative performance of the high-field plug at the design potential **e phi_i/T_i 2.764** is the one open
experimental item, addressed by the 26.49 T plug-coil qualification and ultimately by a plugged end-cell test. Two
secondary caveats follow the same line: the central-cell **beta_c 0.55** is an assumed input rather than an MHD-solved
equilibrium, and the warm-fill that stabilises the DCLC loss-cone leaves a residual Alfven-ion-cyclotron branch that is
a plug-gate caveat, not a showstopper.

## Contents of this package
```
KFE-059_README.md             this file
KFE-059_CITATION.cff          machine-readable citation
KFE-059_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-059_RELATED.md            human-readable interlink index
KFE-059_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-059_REPRODUCE.md          environment + step-by-step re-run
KFE-059_DATA_DICTIONARY.md    field definitions for every data file
KFE-059_NOTICE.md             copyright + rights + no-competing-interests
KFE-059_LICENSE               Apache-2.0 (code / scripts)
KFE-059_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-059_CONTACT.md            public contact -> /contact
KFE-059_MANIFEST.txt          file list (generated)
KFE-059_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-059_public_anchors.json
data/     KFE-059_canonical_anchors.csv · KFE-059_database.csv · KFE-059_sensitivity.csv · KFE-059_dec_ladder.csv · KFE-059_scaling.csv · KFE-059_wham.csv · KFE-059_gates.csv/.json
figures/  KFE-059_fig1_netgain.{png,svg} · KFE-059_fig2_sobol.{png,svg} · KFE-059_fig3_dec.{png,svg} · KFE-059_figures_index.csv
scripts/  KFE-059_make_figures.py · KFE-059_verify_canon.py · KFE-059_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-059_make_figures.py        # regenerate all three figures from data/
python3 KFE-059_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials
resolve in the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and
MetroVolt) is the power machine and carries the net-electric story; the breeder (Hyperion) is a separate machine with a
fuel mission and makes no net-electricity claim. Economics is reported separately and is not part of this deposit. The
sampling and kinetic solves ran on a GPU high-performance-computing campaign; no hardware model or vendor is named, and
no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

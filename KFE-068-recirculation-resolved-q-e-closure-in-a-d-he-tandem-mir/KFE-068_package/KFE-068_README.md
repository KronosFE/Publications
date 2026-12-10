# KFE-068: Recirculation-Resolved Q_E Closure in a D–³He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.61.
DOI **10.5281/zenodo.24546884** (supersedes 10.5281/zenodo.22645860).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The load-bearing power-balance node of **Aegis** and **MetroVolt**, the D–³He tandem-mirror burner of the Kronos line.
A power-producing magnetic mirror is judged not by its physics gain but by its **recirculation-resolved** engineering
gain Q_E, the ratio of gross electrical output to the electrical power pumped back into the plug and thermal-barrier
drive to keep it burning. This record resolves every term of that recirculating loop in a zero-dimensional (0-D),
self-consistent power balance, shows that the operating point is **synchrotron-limited**, closes the balance under two
independent uncertainty quantifications, and names the single carried-open engineering gate, the plug density ratio.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Recirculation-resolved balance, gate BU-L1-A1.** The 0-D balance closes at engineering gain **Q_E = 1.318** at
  fusion power **4298.5 MW**, of which the D–³He channel carries **3868.0 MW** and only **233.95 MW** (f_n **5.44%**) is
  carried by neutrons, at a self-consistent electron temperature **89.72 keV** and an ambipolar plug potential
  **248.75 keV** (e phi_i/T_i **2.764**). Resolving the plant loop gives gross output **3522.0 MWe** (54.1% directly
  converted, 45.9% thermal) against a recirculated drive **2672.0 MWe**, for net **+850.0 MWe**, a recirculating
  fraction **0.759 = 1/Q_E**. The binding magnet is the **26.49 T** plug coil, distinct from the Hyperion breeder
  centrepost at 16.84 T.
- **Synchrotron-limited operating point, gate AG-DR-01.** Holding every plasma parameter fixed, the synchrotron
  radiative-transfer closure moves the gain across breakeven: an optically-thin wall gives **Q_E 0.39**, the adopted
  Albajar-Fidone-Johner (AFJ) reflective cavity **1.32**, and the Trubnikov reflective model **4.56** (synchrotron
  **1803.0 MW** against bremsstrahlung **743.1 MW**, f_rad **0.592**). Net gain requires a first-wall reflectivity
  **R_wall >= 0.83**.
- **Robustness, gates KX-L1-A5-BU, BU-L2-A2, AG-DR-02.** A 40,000-sample global Monte-Carlo returns **Q_E 1.317 plus or
  minus 0.14** with **P(Q_E > 1) = 1.0**; a 25-case design-space scan clears unity over **1.107 to 1.414** with a ridge
  to **1.375**; and a net-power Monte-Carlo pushed to the cliff returns **P(net > 0) = 73%** (5th-95th percentile Q_E
  0.81 to 2.51).
- **The carried-open gate, gate HX-05.** A Saltelli-Sobol decomposition names the plug density ratio the leading
  first-order driver (**S1 = 0.41**), with central-cell beta carrying a large total-order index (**S_T = 0.87**). The
  net-gain condition holds down to a density-ratio floor of **14** against a design value of **16**, a carried margin of
  2.
- **A conservative conversion floor, gate BU-SX-01.** The frozen anchor uses eta_DEC **0.49**, below the ladder floor
  (**0.56** floor, **0.70** Moir-Barr design, **0.85** ideal ceiling), and still returns Q_E 1.318: a floor, not a
  ceiling.
- **WHAM benchmark, gate BU-L2-A3.** Against the Wisconsin HTS Axisymmetric Mirror, a 17 T HTS mirror of the Kronos
  field class, the model reproduces the measured fields (central **0.828 T** modelled versus 0.86, vacuum mirror ratio
  **20.5** versus **19.8**), the kilovolt-class ambipolar potential, and the D-D neutron rate.

## The honest gate
One gate is carried openly. The plug potential, and therefore the entire closure, rests on a plug-to-central density
ratio supplied to the balance as a requirement (r_p **16**) rather than solved from a first-principles plug-formation
model, and it is at the same time the top variance driver. The net-gain condition is stated explicitly: net gain holds
down to **r_p = 14**, a carried margin of 2. Demonstrating that the plug forms and holds this ratio in hardware,
together with the first-wall reflectivity requirement **R_wall >= 0.83** and the assumed, not-yet-MHD-solved central
**beta_c 0.55**, is the load-bearing open item for the burner. WHAM validates only the **unplugged** regime (e
phi_i/T_i 0.03 to 0.07, below the 0.5 plug threshold), so the plugged-branch plug performance at the design potential
**e phi_i/T_i 2.764** is the one open experimental checkpoint, addressed by the 26.49 T plug-coil qualification and
ultimately by a plugged end-cell test.

## Contents of this package
```
KFE-068_README.md             this file
KFE-068_CITATION.cff          machine-readable citation
KFE-068_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-068_RELATED.md            human-readable interlink index
KFE-068_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-068_REPRODUCE.md          environment + step-by-step re-run
KFE-068_DATA_DICTIONARY.md    field definitions for every data file
KFE-068_NOTICE.md             copyright + rights + no-competing-interests
KFE-068_LICENSE               Apache-2.0 (code / scripts)
KFE-068_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-068_CONTACT.md            public contact -> /contact
KFE-068_MANIFEST.txt          file list (generated)
KFE-068_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-068_public_anchors.json
data/     KFE-068_canonical_anchors.csv · KFE-068_branches.csv · KFE-068_ledger.csv · KFE-068_synchrotron.csv · KFE-068_reflectivity.csv · KFE-068_tesens.csv · KFE-068_uq.csv · KFE-068_sensitivity.csv · KFE-068_dec_ladder.csv · KFE-068_mirror.csv · KFE-068_wham.csv · KFE-068_gates.csv/.json · KFE-068_figures_index.csv
figures/  KFE-068_fig1_ledger.{png,svg} · KFE-068_fig2_synchrotron.{png,svg} · KFE-068_fig3_sobol.{png,svg} · KFE-068_fig3_reflectivity.{png,svg}
scripts/  KFE-068_make_figures.py · KFE-068_verify_canon.py · KFE-068_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-068_make_figures.py        # regenerate all three figures from data/
python3 KFE-068_verify_canon.py        # confirm public canon + competing-interests line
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

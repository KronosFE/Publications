# KFE-066: End-Cell, Expander, and Halo Physics in a D–³He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.59.
DOI **10.5281/zenodo.24546878** (supersedes 10.5281/zenodo.22645852).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The end physics of **Aegis**, the D–³He tandem-mirror burner of the Kronos line (the same physics in a second housing
is the MetroVolt data-centre unit). The ends of a tandem mirror set its loss budget: the depth of the confining
potential, the stability of the plug, and the way the end-loss stream is spread and recovered decide whether the whole
machine confines. This record assembles the end-cell, expander and halo physics at the frozen operating point into one
quantified loss budget, and states the single honest gate. A sloshing-ion plug builds the off-midplane confining well,
an ECH thermal barrier makes it affordable, a kinetic stabilizer quenches the residual end-cell mode, the mirror-ratio
knee is diamagnetically deepened, and the expander and direct converter spread and recover the end-loss stream while a
dedicated halo scraper manages the scrape-off layer.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The operating point, gates BU-L1-A10, KX-L1-A18-BU.** Engineering gain **Q_E 1.318**, neutron fraction
  **5.44%**, central-cell field **5.50 T**, plug-coil peak on-conductor field **26.49 T** (the plug plasma sees a
  **17 T** mirror throat), direct-conversion efficiency **eta_DEC 0.70** (design basis; 0.49 floor). The breeder centrepost (**16.84 T**) is a
  separate magnet, kept distinct.
- **The sloshing-ion plug, gate AG-CX-01.** Injecting the plug ions at **50 degrees** (sin-squared 0.587, turning ratio
  1.70) builds twin off-midplane confining wells at **z/L_m ~ 0.24** with a depth **delta_phi ~ +0.38 T_i**.
- **The ECH thermal barrier, gate AG-CX-05.** Holding the central electrons near 90 keV is worth a factor **2.8** in
  engineering gain, lifting Q_E from an end-wall-cooled floor of **0.47** to the frozen **1.318**.
- **The kinetic-stabilizer quench, gate AG-CX-03.** The normalized interchange growth rate falls
  **gamma/omega_ci 0.037 -> 0.024 -> 0.011 -> suppressed** as the stabilizer fraction rises **f_s 0 -> 0.15 -> 0.30 ->
  0.45**, and the saturated amplitude collapses from **145 times to 3 times**; **f_s >= 0.30** stabilizes.
- **The mirror-ratio knee, gates AG-CX-06, AG-DR-03.** The gain saturates, **Q_E 1.18 -> 1.32 -> 1.53** at
  **R_mc 3.3 -> 4.6 -> 6.8**; the knee sits at **R_mc 4.61**, diamagnetically deepened from the vacuum ratio
  **R_vac 3.09** at **beta_c 0.55** (a factor **1.82** below the hard beta = 1 limit).
- **The expander floor, gate AG-CX-11.** The end-wall heat flux falls inversely with the throat-area expansion, so the
  **2.5 MW m-2** limit sets a design floor of **K ~ 1450 times**.
- **End-loss power handling, gates MV-L1-A2, BU-L1-A10.** At the working flux the expander region carries about
  **816 MW**, part of the roughly **3596 MW** total thermal power handled in the housing (the first wall carrying the
  balance at a gentler **1.17 MW m-2**); the axial stream is recovered directly at **eta_DEC 0.49**, and a dedicated
  halo scraper intercepts the scrape-off layer. Four end controllers (KFE-CF-BU-011 through 014) close the loops.

## The honest gate
The confinement physics (Pastukhov-Cohen, thermal barrier, sloshing well) and the stability physics (min-B anchor plus
energetic stabilizer) are established, and each piece benchmarks against WHAM, the gas-dynamic trap, TMX-U and the
classical venetian-blind converter on the conservative side. The single open item is that the **90 keV** ion temperature
and the **D–³He** burn are extrapolations beyond WHAM's present operating regime: provisional anchors to be confirmed at
commissioning, not a completed measurement. A fully self-consistent multi-dimensional kinetic simulation of the coupled
plug is a next-level verification, not a result claimed here. No achieved **Q_E above 1.318** is claimed.

## Contents of this package
```
KFE-066_README.md             this file
KFE-066_CITATION.cff          machine-readable citation
KFE-066_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-066_RELATED.md            human-readable interlink index
KFE-066_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-066_REPRODUCE.md          environment + step-by-step re-run
KFE-066_DATA_DICTIONARY.md    field definitions for every data file
KFE-066_NOTICE.md             copyright + rights + no-competing-interests
KFE-066_LICENSE               Apache-2.0 (code / scripts)
KFE-066_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-066_CONTACT.md            public contact -> /contact
KFE-066_MANIFEST.txt          file list (generated)
KFE-066_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-066_public_anchors.json
data/     KFE-066_canonical_anchors.csv · KFE-066_sloshing.csv · KFE-066_stabilizer.csv · KFE-066_mirrorratio.csv · KFE-066_expander.csv · KFE-066_power_channels.csv · KFE-066_controllers.csv · KFE-066_benchmark.csv · KFE-066_gates.csv/.json
figures/  KFE-066_fig1_stabilizer.{png,svg} · KFE-066_fig2_mirrorratio.{png,svg} · KFE-066_fig3_expander.{png,svg} · KFE-066_figures_index.csv
scripts/  KFE-066_make_figures.py · KFE-066_verify_canon.py · KFE-066_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-066_make_figures.py        # regenerate all three figures from data/
python3 KFE-066_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and MetroVolt)
and the breeder (Hyperion) are named by what they do, and neither is presented here as a net-power plant; the
engineering gain reported here is the ratio of gross electric output to recirculating electric input. Economics is
reported separately and is not part of this deposit. The kinetic and field solves ran on a GPU
high-performance-computing campaign; no hardware model or vendor is named, and no compute-cost information is part of
this record.

Contact: **https://www.kronosfusionenergy.com/contact**

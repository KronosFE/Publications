# KFE-062: Synchrotron Radiation Transport in a D–³He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.55.
DOI **10.5281/zenodo.24546873** (supersedes 10.5281/zenodo.22645772).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The radiation-transport calculation that pins the electron temperature of **Aegis**, the D–³He tandem-mirror burner of
the Kronos line (the same physics in a second housing is the MetroVolt data-centre unit). Unlike a deuterium–tritium
tokamak, a hot D–³He burner is radiation-dominated: at the electron temperatures advanced-fuel reactivity needs, the
plasma loses more charged power to electron-cyclotron (synchrotron) emission than to any other channel, and that loss is
what fixes the optimal electron temperature. This record computes the synchrotron loss from first principles, as a
reabsorption-transport problem rather than a local emissivity, and substitutes it into the engineering-gain balance to
locate the maximum-Q_E operating point.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Radiated-power budget, gate KX-L1-A3-BU.** Of **4298.5 MW** fusion power (neutron fraction **5.44%**, **233.95 MW**
  of neutrons), **4064.55 MW** emerges as charged particles, but **2546.14 MW** (radiated fraction **0.592**), more than
  half of the fusion power, is radiated. The reabsorbed electron-cyclotron term (**1803.04 MW**) is more than twice the
  bremsstrahlung (**743.10 MW**, cross-checked to plus 2.3 percent by the Xie fit, **760.21 MW**).
- **The model-form spread, gate KX-L1-A3-BU.** The three synchrotron closures span two orders of magnitude on identical
  inputs: optically thin **66,677 MW** (physically inadmissible), Trubnikov **918.59 MW**, and the adopted AFJ
  reflective-cavity transport **1803.04 MW**, a **37 times** band between the extremes and a factor of two between the
  two admissible transport models. Only carrying the reabsorption explicitly collapses the band.
- **The maximum-Q_E temperature, gate KX-L1-A3-BU.** Substituting the transport loss into the engineering-gain balance
  gives an interior maximum: Q_E peaks at a self-consistent electron temperature **T_e* 89.72 keV** with
  **Q_E 1.318**, falling to **1.158** at minus 10 percent and **0.887** at plus 10 percent, as the radiated fraction
  climbs **0.447 to 0.592 to 0.778**.
- **Optical depth and verification, gate KX-L1-A3-BU.** The plasma is optically thick to an effective harmonic cutoff
  **n* near 10.4**; the cutoff grows as size to the one-third power, so the synchrotron loss fraction falls as size to
  the minus one-third. A universal reabsorption coefficient **24.74579** is reproduced to **2.6e-15** against its closed
  form, a byte-level verification anchor.
- **Breeder versus burner, gates KX-L1-A3 and KX-L1-A3-BU.** In the compact spherical-tokamak breeder at
  deuterium-tritium-like temperatures, synchrotron loss is **1.8 percent** of fusion power and bremsstrahlung **3.7
  percent**, a small correction; in the D–³He burner the synchrotron fraction jumps by more than twenty times, to **42
  percent**. The breeder centrepost (**16.84 T**) and the burner plug coil (**26.49 T**) are distinct magnets.

## The honest requirement
One hard requirement is carried openly. Because the reabsorbed synchrotron power scales as the square root of (1 minus
the wall reflectivity), net-breakeven closure requires a first-wall power-reflectivity **R_wall above about 0.83**
(gate AG-DR-01); a reflectivity of 0.90 returns 1904 MW against the 1803 MW design value, and below the floor the
synchrotron loss overwhelms the direct-conversion stream and Q_E drops below unity. The reflective first wall does
double duty as plasma-facing surface and synchrotron mirror, and must stay reflective under the erosion, redeposition
and neutron damage of service. Two model limits follow the same line: the transport calculation sets the operating
temperature on a reduced-order 0-D balance and does not by itself establish the plug-gated confinement closure
(companion mirror-physics papers), and the finite-mirror end factor is an analytic bracket, not a full
three-dimensional reflective-cavity solve, which is the natural follow-on.

## Contents of this package
```
KFE-062_README.md             this file
KFE-062_CITATION.cff          machine-readable citation
KFE-062_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-062_RELATED.md            human-readable interlink index
KFE-062_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-062_REPRODUCE.md          environment + step-by-step re-run
KFE-062_DATA_DICTIONARY.md    field definitions for every data file
KFE-062_NOTICE.md             copyright + rights + no-competing-interests
KFE-062_LICENSE               Apache-2.0 (code / scripts)
KFE-062_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-062_CONTACT.md            public contact -> /contact
KFE-062_MANIFEST.txt          file list (generated)
KFE-062_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-062_public_anchors.json
data/     KFE-062_canonical_anchors.csv · KFE-062_sync_models.csv · KFE-062_maxqe.csv · KFE-062_optical_depth.csv · KFE-062_size_scaling.csv · KFE-062_reflectivity.csv · KFE-062_breeder_burner.csv · KFE-062_gates.csv/.json
figures/  KFE-062_fig1_maxqe.{png,svg} · KFE-062_fig2_syncmodels.{png,svg} · KFE-062_fig3_reflectivity.{png,svg} · KFE-062_figures_index.csv
scripts/  KFE-062_make_figures.py · KFE-062_verify_canon.py · KFE-062_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-062_make_figures.py        # regenerate all three figures from data/
python3 KFE-062_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and MetroVolt)
is the power machine and carries the engineering-gain story; the breeder (Hyperion) is a separate machine with a fuel
mission and makes no net-electricity claim. Economics is reported separately and is not part of this deposit. The heavy
sweeps and kinetic solves ran on a GPU high-performance-computing campaign; no hardware model or vendor is named, and no
compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

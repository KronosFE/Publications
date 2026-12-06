# KFE-073: Data-Center Integration of a D–³He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.66.
DOI **10.5281/zenodo.24546891** (supersedes 10.5281/zenodo.22645919).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The facility-integration study of **MetroVolt**, the data-center housing of the Kronos D–³He tandem-mirror
burner (the same machine in a forward-base housing is Aegis). A compact burner sited next to the load it serves is not
merely a reactor but a **facility**, held to reliability, efficiency, and heat-management standards that no plasma result
answers. This record states the facility-integration problem as governing equations and resolves three questions with
explicit mathematics and a Monte-Carlo campaign: can the plant hold a Tier-IV service-level agreement, can it run at a
competitive power usage effectiveness, and can its large reject heat be turned from a cooling liability into a delivered
product.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Reliability, anchor MV-CX-22.** A 2500-trial Monte-Carlo availability model of a repairable k-out-of-M fleet
  resolves the Tier-IV target of **99.995%** (about 26.3 minutes of downtime a year). A baseline **N+1** fleet of
  2000-hour-MTBF modules clears it only **13%** of the time, while higher-reliability modules (about **8000**-hour MTBF,
  **0.85**) or an **N+2** configuration (**0.77**) meet it. Four-nines availability is engineered, grid-tied, with an
  honest islanded ceiling near **99.9%**.
- **Behind-the-meter placement, anchor MV-CX-18.** Delivering behind the meter raises delivered availability by **6.3**
  points, **98.5** against **92.2%**, and cuts time-to-power from **78** to **30** months by skipping a roughly
  **48**-month interconnection queue.
- **PUE-reduction pathway, anchor MV-CX-14.** A composed lever stack (DC-native conversion -0.05, direct-liquid cooling
  -0.07, waste-heat absorption cooling -0.04, auxiliary and lighting -0.02) takes facility PUE from **1.35** to
  **1.17**. With a reuse factor **0.25** the energy-reuse effectiveness reaches **ERE = 1.17 - 0.25 = 0.92**, a net
  energy exporter above its own overhead.
- **Waste-heat reuse, anchors MV-CX-12 and MV-CX-13.** A double-effect LiBr absorption chiller (COP **1.35**) covers the
  full **100 MWth** facility cooling load on **74 MWth** of the roughly **800 MWth** reject and cuts electric cooling by
  **91%** (**16.7** to **1.5 MWe**). Direct-liquid capture of **0.90** of the IT heat at **55 C**, lifted to **75 C** at
  a heat-pump coefficient **8.7**, delivers a useful-heat reuse factor near **1.0**.
- **Firming and maintenance, anchors MV-CX-23, MV-CX-15, MV-CX-24.** A baseload source (capacity factor about **0.93**)
  firms a 24/7 compute load at about **1.2x** nameplate with buffer-only storage, against **3.3** to **4.8x** and
  **100** to **215** hours for variable renewables. Combined-heat-and-power lifts annual energy utilisation from about
  **42%** to about **64%**. N+2 redundancy cuts single-fault maintenance exposure from about **10,190** to about **856**
  minutes a year, a **12x** improvement.
- **Inherited burner operating point, gate BU-L1-A1.** The frozen burner design point the facility budgets sit on:
  engineering gain **Q_E 1.318**, recirculating fraction **0.76**, about **850 MW** net electric, plug-coil peak field
  **26.49 T**, direct-converter efficiency **0.70** (design basis; 0.49 floor).

## The honest gate
One gate is carried openly. Fully islanded operation, the plant serving its load with no grid connection at all, reaches
an availability ceiling near **99.9%** (three nines), not four, because a self-contained fleet has no external source to
draw on during a coincident-outage tail. True four-nines availability uses a grid tie for ride-through, which is the same
hybrid behind-the-meter-plus-grid topology the placement analysis independently recommends. A baseline N+1 fleet does not
clear Tier-IV alone (13%); the reliability requirement, a longer module MTBF or a second spare, is stated as an explicit,
falsifiable number rather than left as an aspiration.

## Contents of this package
```
KFE-073_README.md             this file
KFE-073_CITATION.cff          machine-readable citation
KFE-073_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-073_RELATED.md            human-readable interlink index
KFE-073_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-073_REPRODUCE.md          environment + step-by-step re-run
KFE-073_DATA_DICTIONARY.md    field definitions for every data file
KFE-073_NOTICE.md             copyright + rights + no-competing-interests
KFE-073_LICENSE               Apache-2.0 (code / scripts)
KFE-073_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-073_CONTACT.md            public contact -> /contact
KFE-073_MANIFEST.txt          file list (generated)
KFE-073_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-073_public_anchors.json
data/     KFE-073_sla.csv - KFE-073_tier_iv.csv - KFE-073_availability.csv - KFE-073_btm.csv - KFE-073_pue_lever.csv - KFE-073_wasteheat.csv - KFE-073_cop_model.csv - KFE-073_capacity_factor.csv - KFE-073_maintenance.csv - KFE-073_canonical_anchors.csv - KFE-073_gates.csv/.json
figures/  KFE-073_fig1_tieriv.{png,svg} - KFE-073_fig2_btm.{png,svg} - KFE-073_fig3_pue.{png,svg} - KFE-073_fig4_wasteheat.{png,svg} - KFE-073_figures_index.csv
scripts/  KFE-073_make_figures.py - KFE-073_verify_canon.py - KFE-073_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-073_make_figures.py        # regenerate all four figures from data/
python3 KFE-073_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. No economic quantity of any kind appears; any economic analysis is reported separately. All numerical
values are frozen public-canon anchors, each carrying its serial; the serials resolve in the Physics De-Risking Register
(KFE-001). The product lines are named by function: the burner (MetroVolt and Aegis) is the demand-adjacent power
machine; the breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The
availability, delivery and thermal solves ran on a GPU high-performance-computing campaign; no hardware model or vendor
is named, and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

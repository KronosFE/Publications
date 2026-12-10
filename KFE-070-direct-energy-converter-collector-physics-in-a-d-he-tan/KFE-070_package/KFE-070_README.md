# KFE-070: Direct-Energy-Converter Collector Physics in a D–³He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.63.
DOI **10.5281/zenodo.24546886** (supersedes 10.5281/zenodo.22645858).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The direct-energy-converter (DEC) collector physics of the Kronos D–³He tandem-mirror burner (**Aegis** in its
islanded forward-base housing, **MetroVolt** in its data-centre housing, two housings of one machine). The burner
delivers the bulk of its useful output as a stream of fast charged particles, and a direct energy converter decelerates
that stream against a graded set of electrodes to draw its kinetic energy off as high-voltage direct current, with no
thermal cycle. This record casts the collector as a one-sided energy quantiser of the end-loss spectrum, derives the
electrode-placement optimum and the space-charge and secondary-emission corrections, matches the frozen module
efficiency, and carries the result to a quantitative, HVDC-native grid interface.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Collector efficiency ladder, anchor BV-10.** The module collector reaches **eta_dec = 0.70** at three stages and
  **0.83** at six over the end-loss spectrum (mean **428 keV**, **34%** fractional width, escaping-ion band
  **253 to 513 keV**), with a grid sub-efficiency **0.93**. A graded practical design holds the **0.70** value at
  **10 to 13** stages (MV-CX-27).
- **Space-charge-limited grid optimum, anchor MV-L1-A3.** Each decelerating gap is a Child-Langmuir diode; for protons
  at the ion decelerating potential **248.7 kV** the passable current density scales as the three-halves power of the
  potential over the gap width squared, setting the optimum spacing. The particle-in-cell model reproduces the analytic
  limit to discretisation error.
- **Scope ladder, anchor BU-SX-01.** The plant's conservative floor is **0.49**, below the model floor **0.56**,
  on a ladder with the design value **0.70** and the ideal proton-only ceiling **0.85**, so the power balance carries
  margin against the converter.
- **Throttling robustness, anchor MV-CX-27.** The efficiency falls only **0.70 to 0.687** over a six-fold turndown to
  16 percent load while the decelerating potential shifts about 5 percent.
- **HVDC-native grid interface, anchors MV-L1-A3/A6, MV-CX-04, MV-CX-03.** The direct-DC path reaches the bus in
  **three** conversion stages against **five to six** for an AC path, through a single silicon-carbide
  dual-active-bridge at **98.85%** (15.8 kHz) that beats a solid-state-transformer path by **3.0** points with one fewer
  stage; the gross HVDC-native delivery is **54.1%**. One percent ripple needs only about **234 microfarads**, far below
  the about **4.9 millifarads** of ITIC ride-through hold-up that dominates the bank.
- **Traveling-wave comparison, anchor AG-CX-12.** A traveling-wave converter gives only about **51%** at the raw
  **34%** end-loss spread and needs an upstream buncher, so the electrostatic multi-stage collector is the primary path.
- **Collector electrode, anchors HX-19, BR-SXD-01, BR-L2-A37.** The electrode W48Ti33Cr10Ta4V4 has a density-functional
  formation energy **-92 meV/atom** (tantalum-free family **-15**), favouring a single-phase BCC solid solution, from
  the same qualified low-activation refractory palette as the rest of the plasma-facing set.
- **Reference operating point, gate BU-L1-A1.** The frozen burner operating point the converter serves: net engineering
  gain **Q_E 1.318**, neutron fraction **5.44%**, end-plug peak field **26.49 T**, D–³He proton branch **14.68 MeV**.

## The honest gate
One gate is carried openly. The collector efficiencies are validated at module level in simulation (an electrostatic
particle-in-cell model of a single periodic cell over the measured spectrum with the space-charge and secondary-emission
physics resolved) and cross-checked against the published Venetian-blind and beam-direct-converter record. The one open
confirming measurement is a collector-prototype beam bench that recovers the staircase efficiency on real hardware at
the burner's potential and current density. Until that bench exists, the plant is deliberately anchored at 0.49, below
the model floor of 0.56, so the design carries margin against the converter rather than depending on its best case.

## Contents of this package
```
KFE-070_README.md             this file
KFE-070_CITATION.cff          machine-readable citation
KFE-070_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-070_RELATED.md            human-readable interlink index
KFE-070_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-070_REPRODUCE.md          environment + step-by-step re-run
KFE-070_DATA_DICTIONARY.md    field definitions for every data file
KFE-070_NOTICE.md             copyright + rights + no-competing-interests
KFE-070_LICENSE               Apache-2.0 (code / scripts)
KFE-070_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-070_CONTACT.md            public contact -> /contact
KFE-070_MANIFEST.txt          file list (generated)
KFE-070_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-070_public_anchors.json
data/     KFE-070_ladder.csv · KFE-070_scope_ladder.csv · KFE-070_spectrum.csv · KFE-070_grid_path.csv · KFE-070_throttle.csv · KFE-070_canonical_anchors.csv · KFE-070_gates.csv/.json
figures/  KFE-070_fig1_ladder.{png,svg} · KFE-070_fig2_spectrum.{png,svg} · KFE-070_fig3_grid.{png,svg} · KFE-070_fig3_throttle.{png,svg} · KFE-070_figures_index.csv
scripts/  KFE-070_make_figures.py · KFE-070_verify_canon.py · KFE-070_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-070_make_figures.py        # regenerate all three figures from data/
python3 KFE-070_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and MetroVolt) is
the power machine that recovers its output by direct conversion; the breeder (Hyperion) is a separate machine with a fuel
mission and makes no net-electricity claim. The end-plug field is held distinct throughout from the breeder centrepost.
Economics is reported separately and is not part of this deposit. The collector particle-in-cell, density-functional and
power-electronics solves ran on a GPU high-performance-computing campaign; no hardware model or vendor is named, and no
compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

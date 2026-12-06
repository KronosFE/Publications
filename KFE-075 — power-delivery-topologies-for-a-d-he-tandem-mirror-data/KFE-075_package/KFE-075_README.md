# KFE-075: Power-Delivery Topologies for a D–³He Tandem-Mirror Data-Center Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.68.
DOI **10.5281/zenodo.24546897** (supersedes 10.5281/zenodo.22645941).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The power-delivery architecture down-select for **MetroVolt**, the data-center housing of the Kronos D–³He tandem-mirror
burner (the same machine in its islanded forward-base housing is **Aegis**). Because the direct-energy converter is a
high-voltage DC source by construction, the balance of plant becomes a set of down-select decisions a conventional
alternating-current plant never faces. This record poses four as formal optimisation and stability problems on a
DC-native bus, derives their governing equations, solves them on a GPU-accelerated reduced-order campaign, and settles
each with a number. It is the architecture study that sits above the companion DEC-to-load interface paper.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The four decisions (public canon)
- **(i) The solid-state transformer is redundant, gate MV-CX-04.** A cascaded source-to-chip efficiency model shows the
  DEC-direct path reaches **88.39%** against **85.43%** for an SST-fed path, **+2.96** points with one fewer conversion
  stage, because the AC front end does not exist on a DC source and the isolation an SST would provide collapses into a
  single silicon-carbide dual-active-bridge at its arithmetic-geometric-mean optimum, **f&#9733; = 15.81 kHz**,
  **&eta;_DAB = 98.85%**.
- **(ii) The plant is grid-forming, gate MV-CX-10.** A single-bus swing-equation model of a **6%** generation-loss event
  on a **1 GVA** island (H = 3 s) shows a sub-**10 ms** fast-frequency response lifting the frequency nadir by
  **0.527 Hz** (**49.373** to **49.900 Hz**, clear of the 49.5 Hz under-frequency load-shed line) and enabling the
  black-start and islanding a grid-following plant cannot.
- **(iii) The DC-bus fault is bounded, gate MV-CX-05.** A closed-form LC-discharge analysis of a 10 kV bus (5 mF, 5
  &micro;H, Z_c 0.032 &Omega;) gives a **316.2 kA** undamped resonant peak at **248 &micro;s**; a **2 &micro;s**
  silicon-carbide solid-state breaker bounds the fault to about **4 kA** (**1.3%** of the peak), and the converter's
  current limit caps a source fault to about **3 kA** against about **50 kA** from the grid, **17&times;** lower.
- **(iv) Ride-through is a load-classification choice, gate MV-CX-25.** Cross-timescale energy sizing at **200 Wh/kg**
  gives a full-IT bridge (30 MW, 5 min) a **12.5 t** battery; the design instead sheds gracefully to a **2.5 t** critical
  set (6 MW) with a **3.3 t** black-start battery (5 MW), not a full-IT uninterruptible supply.
- **Reference operating point, gate BU-CX-01.** The burner point carried to the bus: engineering gain **Q_E 1.318**,
  direct-conversion fraction **0.49**, parasitic-neutron fraction **5.44%**, plug field **26.49 T** (a distinct magnet
  from the breeder's 16.84 T centrepost).

## The honest gate
The one open item is the minutes-scale full-IT ride-through: holding the entire 30 MW IT load through a five-minute event
would need the **12.5 t** battery the design does not carry, resolved by graceful load-shed to the **2.5 t** critical
set, a workload-orchestration decision rather than a physical limit. Two further caveats bound the scope: the
dual-active-bridge loss coefficients are a representative silicon-carbide model, so the absolute &eta;_DAB carries about
plus or minus 0.3 points while f&#9733; is robust; and the swing nadir uses lumped island parameters, so the robust claim
is the ordering (a fast fast-frequency response raises the nadir above load-shed), confirmed across the GPU ensemble,
not the exact 0.527 Hz. A full weak-grid, multi-inverter grid-forming certification is a follow-on.

## Contents of this package
```
KFE-075_README.md             this file
KFE-075_CITATION.cff          machine-readable citation
KFE-075_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-075_RELATED.md            human-readable interlink index
KFE-075_PROVENANCE.md         codes, canon anchors, firewall, v1->v2 changelog
KFE-075_REPRODUCE.md          environment + step-by-step re-run
KFE-075_DATA_DICTIONARY.md    field definitions for every data file
KFE-075_NOTICE.md             copyright + rights + no-competing-interests
KFE-075_LICENSE               Apache-2.0 (code / scripts)
KFE-075_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-075_CONTACT.md            public contact -> /contact
KFE-075_MANIFEST.txt          file list (generated)
KFE-075_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-075_public_anchors.json
data/     KFE-075_canonical_anchors.csv · KFE-075_dab.csv · KFE-075_cascade.csv · KFE-075_swing.csv · KFE-075_convergence.csv · KFE-075_fault.csv · KFE-075_i2t.csv · KFE-075_sourcefault.csv · KFE-075_energy.csv · KFE-075_gates.csv/.json
figures/  KFE-075_fig1_dab.{png,svg} · KFE-075_fig2_cascade.{png,svg} · KFE-075_fig3_swing.{png,svg} · KFE-075_fig4_fault.{png,svg} · KFE-075_fig5_battery.{png,svg} · KFE-075_figures_index.csv
scripts/  KFE-075_make_figures.py · KFE-075_verify_canon.py · KFE-075_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-075_make_figures.py        # regenerate all five figures from data/
python3 KFE-075_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and MetroVolt) is
the power machine and carries the net-electric story; the breeder (Hyperion) is a separate machine with a fuel mission
and makes no net-electricity claim. The burner and breeder magnets are held distinct throughout; the mirror plug
(26.49 T) and the breeder centrepost (16.84 T) are two different magnets in two different machines. The reduced-order
anchors ran on an in-house HPC node and the design-space sweeps on a GPU high-performance-computing platform; no hardware
model or vendor is named, and no compute-cost information is part of this record. Only technical metrics are reported;
economics, siting and service-level content are separate and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

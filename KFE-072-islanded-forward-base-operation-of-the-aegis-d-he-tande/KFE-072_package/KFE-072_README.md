# KFE-072: Islanded Forward-Base Operation of the Aegis D–³He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.65.
DOI **10.5281/zenodo.24546888** (supersedes 10.5281/zenodo.22645862).
Authors: P. I. Ford and G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The islanded-operation case for **Aegis**, the Kronos D–³He tandem-mirror burner packaged as a hardened, fixed
defense installation. A forward installation cannot assume a grid tie or a steady fuel convoy; it must form its own grid
and run a long endurance on a small, self-carried fuel charge. Because the burner reaction is largely neutron-lean and
its electrical output is taken from an electrostatic direct energy converter (DEC) rather than a steam cycle, it is
unusually well matched to grid-forming, islanded service. This record formalises the islanded envelope as a coupled set
of governing problems (a Pastukhov-plugged tandem-mirror power balance, a direct-conversion net-power model, a
microgrid load-following control problem with a certified stability bound, a black-start energy audit, and a fuel-cycle
inventory system) and reports the frozen results across the operating envelope, the breeder-burner helium-3 symbiosis,
the burn-lean neutron trade, and the fleet-closure requirement.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen baseline; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Frozen operating point, gate BU-L1-A1.** Engineering gain **Q_E 1.318**, neutron fraction **f_n 5.44%**, DEC
  efficiency **eta_DEC 0.70** (design basis; 0.49 floor). The net fraction delivered to the bus after recirculation is **1 - 1/Q_E = 0.241**. The
  26.49 T plug field is a distinct magnet from the companion Hyperion breeder's 16.84 T spherical-tokamak centrepost.
- **Net-output scaling, gate KX-L1-A9.** Net electric output is near-linear in central-cell length: **+104.2 / +850.0 /
  +2831.9 MWe** at **55 / 440 / 1400 m**, at a fixed first-wall load **q_wall 1.17 MW/m2** and power density **4.20
  MW/m3**; the power-law fit is P_net ~ 1.86 L^1.02 (exponent within 2% of unity). One archetype spans base-scale
  directed-energy loads through utility scale by geometry alone.
- **Islanded load-following, gate AG-CX-20.** A millisecond-class DEC trim gives a **0 to 104 MWe** islanded
  load-following depth; a **246 MWe / 1.1 MWh** buffer bridges the **8 s** plasma-response lag under a control-barrier
  stability clamp. Bridging a full-depth step needs about 0.23 MWh, well inside the 1.1 MWh buffer.
- **Black-start, gate AG-SX-01.** An adjudicated electrical store of **18.4 MWh** (= 8.0 MWh delivered / wall-plug
  efficiency 0.435) cold-starts the plant with no external grid; this is about **2.5x** the earlier 7.4 MWh reference,
  which had counted delivered energy rather than the electrical store. The store is recharged from the plant's own
  output in normal service.
- **Fuel autonomy, gates AG-L1-A8, AG-CX-17, AG-L1-A6.** One year of autonomy is a **~1 t** package (**21.3 kg He-3 +
  30 kg D**) whose binding quantity is a **~0.5 kg/day** makeup throughput, not storage volume (**under 0.8 m3**); the
  in-vessel startup charge is **~0.3 g**, and about 18% of the makeup is offset by in-situ breeding.
- **Helium-3 symbiosis, gates BR-OUT-2, BR-CX-16, MV-CX-29.** The Hyperion breeder banks **~0.9 kg/yr** of He-3 per
  unit through tritium decay (half-life 12.32 yr, decay constant 0.0563 /yr) and co-produces **~154 g/yr** in its own
  plasma; the burner recycles **~18.1%** of its He-3 in-machine and self-breeds tritium at **~32 kg/fpy** (31% burned in
  situ).
- **Burn-lean siting knob, gate AG-CX-16.** Pumping bred tritium before it burns removes **60.0%** of the neutron power
  (**234 to 93.5 MW**, down to the D-D 2.45 MeV floor) for a **~4%** fusion-power cost: a tunable neutron signature with
  no hardware change.

## The honest gate
One gate bounds the fleet case: **fleet-scale helium-3 supply**. A plant-scale burner's **170.2 kg/fpy** net helium-3
demand requires **~45 to 190 breeders per burner** across the plausible breeding-ratio range (TBR 1.186 to 1.80), so the
indigenous breeder-burner flows seed and partly sustain the loop but do not close it at deployable ratios; fleet-scale
helium-3 is lunar-gated on a late-2030s schedule (BR-OUT-4). Near-term units run on bankable, tritium-derived and
self-bred helium-3. Separately, the islanded load-following envelope (AG-CX-20) is a modelled, concept-class result: the
DEC-trim, buffer-rating and black-start numbers are adjudicated gates, while the full closed-loop demonstration on the
plant twin is the next verification step.

## Contents of this package
```
KFE-072_README.md             this file
KFE-072_CITATION.cff          machine-readable citation
KFE-072_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-072_RELATED.md            human-readable interlink index
KFE-072_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-072_REPRODUCE.md          environment + step-by-step re-run
KFE-072_DATA_DICTIONARY.md    field definitions for every data file
KFE-072_NOTICE.md             copyright + rights + no-competing-interests
KFE-072_LICENSE               Apache-2.0 (code / scripts)
KFE-072_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-072_CONTACT.md            public contact -> /contact
KFE-072_MANIFEST.txt          file list (generated)
KFE-072_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-072_public_anchors.json
data/     KFE-072_canonical_anchors.csv - KFE-072_scaling.csv - KFE-072_loadfollow.csv - KFE-072_blackstart.csv - KFE-072_fuel.csv - KFE-072_symbiosis.csv - KFE-072_burnlean.csv - KFE-072_fleet.csv - KFE-072_gates.csv/.json
figures/  KFE-072_fig1_scaling.{png,svg} - KFE-072_fig3_blackstart.{png,svg} - KFE-072_fig4_symbiosis.{png,svg} - KFE-072_fig5_burnlean.{png,svg} - KFE-072_fig6_fleet.{png,svg} - KFE-072_figures_index.csv
scripts/  KFE-072_make_figures.py - KFE-072_verify_canon.py - KFE-072_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-072_make_figures.py        # regenerate the figures from data/
python3 KFE-072_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis) is the power
machine and carries the net-electric story; the breeder (Hyperion) is a separate machine with a fuel mission and makes
no net-electricity claim. Economics is reported separately and is not part of this deposit. The offline multi-physics
Monte-Carlo, the twin retraining and the model-discovery pipeline ran on a GPU high-performance-computing campaign; no
hardware model or vendor is named, and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

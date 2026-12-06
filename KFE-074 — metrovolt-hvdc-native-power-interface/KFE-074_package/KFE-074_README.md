# KFE-074: The Direct-Energy-Converter-to-Load Interface in a D–³He Tandem-Mirror Data-Center Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.67.
DOI **10.5281/zenodo.24546894** (supersedes 10.5281/zenodo.22645783).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The electrical interface of **MetroVolt**, the data-center housing of the Kronos D–³He tandem-mirror burner (the same
machine in its islanded forward-base housing is **Aegis**). A fusion generator built around direct energy conversion is
not an alternating-current machine wearing a direct-current mask: it is intrinsically a high-voltage direct-current
source, and that fact reshapes the electrical interface between the reactor and its load. This record formalises that
interface, from the collector current-voltage tiers through the conversion cascade to the 800 V rack bus, and reduces it
to a set of governing equations and a verified numerical model.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The converter is HVDC-native, gate BU-L1-A1 / MV-L1-A3.** The direct-energy converter decelerates the **2719.7 MW**
  charged axial end-loss on biased grids at a potential set by the ion-confining potential **248.75 keV**, so the natural
  output is a voltage in the **50 to 250 kV** high-voltage direct-current class, with no synchronous machine and no
  grid-frequency node.
- **About half of gross output is HVDC-native, gate MV-L1-A3.** The converter delivers **1332.7 MW** as HVDC at the
  canonical efficiency **0.49**, an HVDC-native share of **42%** of gross output, rising to **54%** at the register
  module constant **0.70** and crossing one half near **0.62**.
- **Fewer conversions to the bus, gate MV-L1-A3.** The HVDC-native chain reaches the **800 V** rack bus in **2 to 3**
  conversions (about **96.5%** delivered); a conventional alternating-current plant takes **4 to 5** (about **93.2%**).
  The per-unit advantage is **1.035**, and the grid-frequency node is removed entirely.
- **The gross-to-net amplifier, gate MV-L1-A1.** Operating near **Q_E = 1.318** makes net export a stiff lever: the
  amplifier **A = Q_E/(Q_E - 1) = 4.14**, so a 10% plasma dip cuts net export by **41%**, independent of the converter
  efficiency.
- **Load-following is electronic, gate MV-L1-A3.** The plasma clocks (particle time **3.73 s**, thermal transient of
  order 1 s) are **64 to 212** times slower than a 10 to 100 ms data-center load transient, while the electronics
  respond in about **1.5 ms**. A PI-regulated 800 V bus with a dump/storage buffer returns to plus/minus 0.5% within
  about **2.5 ms** of a 40% step, a peak dip of **0.85%** (6.8 V).
- **Reference operating point, gate BU-L1-A1.** The burner operating point this interface sits on: engineering gain
  **Q_E 1.318**, neutron fraction **5.44%**, plug-coil peak field **26.49 T**, D–³He proton branch **14.68 MeV**,
  direct-converter efficiency **0.49**.

## The honest gate
One assumption is load-bearing. The converter efficiency eta_DEC is an assumed module constant, not a first-principles
output: the register carries **0.70** near the top of published venetian-blind experience, and the Tier-2 freeze adopts
the conservative canonical **0.49**. Every efficiency-sensitive quantity, the HVDC-native share and the absolute HVDC
power, inherits that assumption, which is why the share is reported as a band. The architectural results, the stage
count, the voltage class, the load-following partition, and the amplifier A = Q_E/(Q_E - 1), do not depend on it. The
interface also inherits the plasma-side plug-density requirement that gates the burner operating point, and the
direct-current choice moves the fault-protection burden to fast direct-current breaking (about 160 kA per-zone
prospective fault, cleared in about 5 microseconds), developed in the companion power-delivery study.

## Contents of this package
```
KFE-074_README.md             this file
KFE-074_CITATION.cff          machine-readable citation
KFE-074_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-074_RELATED.md            human-readable interlink index
KFE-074_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-074_REPRODUCE.md          environment + step-by-step re-run
KFE-074_DATA_DICTIONARY.md    field definitions for every data file
KFE-074_NOTICE.md             copyright + rights + no-competing-interests
KFE-074_LICENSE               Apache-2.0 (code / scripts)
KFE-074_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-074_CONTACT.md            public contact -> /contact
KFE-074_MANIFEST.txt          file list (generated)
KFE-074_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-074_public_anchors.json
data/     KFE-074_canonical_anchors.csv · KFE-074_dcfrac.csv · KFE-074_power_ledger.csv · KFE-074_cascade.csv · KFE-074_amplifier.csv · KFE-074_bus_step.csv · KFE-074_convergence.csv · KFE-074_gates.csv/.json
figures/  KFE-074_fig1_hvdc_share.{png,svg} · KFE-074_fig2_cascade.{png,svg} · KFE-074_fig3_bus_step.{png,svg} · KFE-074_figures_index.csv
scripts/  KFE-074_make_figures.py · KFE-074_verify_canon.py · KFE-074_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-074_make_figures.py        # regenerate all three figures from data/
python3 KFE-074_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and MetroVolt) is
the power machine and carries the net-electric story; the breeder (Hyperion) is a separate machine with a fuel mission
and makes no net-electricity claim. The burner and breeder magnets are held distinct throughout. The reduced-order,
interface, particle-in-cell and neutron solves ran on a GPU high-performance-computing campaign; no hardware model or
vendor is named, and no compute-cost information is part of this record. Economics, siting and service-level content are
reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

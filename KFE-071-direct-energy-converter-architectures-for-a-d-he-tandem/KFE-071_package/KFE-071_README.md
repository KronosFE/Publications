# KFE-071: Direct-Energy-Converter Architectures for a D–³He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.64.
DOI **10.5281/zenodo.24546887** (supersedes 10.5281/zenodo.22645935).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The direct-energy-converter (DEC) down-select of **Aegis / MetroVolt**, the D–³He tandem-mirror burner of the Kronos
line (Aegis in its forward-base housing, MetroVolt in its data-centre housing, two housings of one machine). A
tandem-mirror burner deposits most of its fusion power in charged particles that leave the ends as a fast, directed ion
stream, so the converter that decelerates that stream against a graded collector is the single component that sets the
plant's electrical efficiency. This record compares the candidate collector architectures against one common, realistic
end-loss spectrum and selects the baseline, with the engineering gain held fixed.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The common end-loss spectrum, anchor BV-10.** From the frozen operating point the incident end-loss is a
  flux-weighted Maxwellian over the ion-confining potential **248.7 keV** at an ion temperature **90 keV**: mean
  **428.5 keV**, 1st/99th percentiles **262/845 keV**, raw fractional spread **0.30**. Every architecture is scored
  against this single input.
- **The periodic electrostatic collector, anchor BV-10.** Cast as a retarding-field quantile-optimisation problem, the
  module efficiency is bounded above by the grid transparency (**eta_DEC <= eta_grid**). Solved by Monte Carlo over the
  full spectrum it clears the canonical **eta_DEC = 0.70** at **three stages (0.727)**, reaches **0.834 at six**, and
  asymptotes to the ceiling **eta_grid = 0.93**; the 0.70 target survives down to a net grid transparency **0.78**.
- **The traveling-wave converter, anchor AG-CX-12.** The TWDEC extraction efficiency is Gaussian in the beam spread,
  **eta_TW = 0.80 exp[-sigma_E^2 / (8 x 0.18^2)]**: **0.75 to 0.80** on a narrow pre-bunched beam but only **0.57** at
  the raw **0.30** spread, below the electrostatic baseline. It is retained as a second-stage, tail-converter option
  behind a velocity-buncher.
- **The stage-placement strategy, anchor MV-CX-27.** Energy-optimal (quantile) spacing meets 0.70 at **three** stages
  against about **thirteen** for uniform-voltage spacing, a factor of four in hardware count; the collector is
  throttle-robust, **eta_DEC 70.0 to 68.7 percent** as load drops to 16 percent (phi_i **248.7 to 235.1 keV**).
- **The system power balance, anchor BU-L1-A10.** The axial charged end-loss **P_ax = 2719.7 MW** routed to the DEC
  (**f_dir = 0.495**; eta_DEC at the 0.70 design basis, 0.49 floor) yields **1903.8 MWe** directly (54.1 percent of gross) and **1618.2 MWe** thermally for a gross
  **3522.0 MWe** against a recirculating **2672.0 MWe**, a **net 850 MWe**, **Q_E = 1.318**, exhaust-to-electric
  **0.640**. The downstream HVDC-native path reaches **88.4 percent** end-to-end in three stages against **85.4 percent**
  for a solid-state-transformer path in four (MV-CX-01/04).
- **Reference operating point, gate BU-L1-A1.** Engineering gain **Q_E 1.318**, neutron fraction **5.44 percent**,
  plug-coil peak field **26.49 T**, D–³He proton branch **14.68 MeV**.

## The honest gate
One engineering item is carried openly. The collector efficiencies here are from retarding-field and velocity-acceptance
models over the validated end-loss spectrum, not from a full electromagnetic particle-in-cell design of the grids:
space-charge limits, beamlet neutralisation, and secondary-electron transport at the exhaust power density are
constraints on the module's **power density and thermal** handling, not on its efficiency. The single open item is grid
erosion and lifetime under the sustained **428 keV** end-loss flux (AG-CX-10): it sets the collector maintenance interval
and the electrode-material choice, and it is the next scheduled run, a GPU-fleet velocity-space particle-in-cell of the
grids coupled to the electrode-alloy sputtering response. It refines the module's durability, not its efficiency, and
does not change the architecture selection. The Venetian-blind (AG-CX-09) and periodic-electrostatic-plug (AG-CX-13)
collectors are carried as staged builds rather than measured points.

## Contents of this package
```
KFE-071_README.md             this file
KFE-071_CITATION.cff          machine-readable citation
KFE-071_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-071_RELATED.md            human-readable interlink index
KFE-071_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-071_REPRODUCE.md          environment + step-by-step re-run
KFE-071_DATA_DICTIONARY.md    field definitions for every data file
KFE-071_NOTICE.md             copyright + rights + no-competing-interests
KFE-071_LICENSE               Apache-2.0 (code / scripts)
KFE-071_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-071_CONTACT.md            public contact -> /contact
KFE-071_MANIFEST.txt          file list (generated)
KFE-071_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-071_public_anchors.json
data/     KFE-071_spectrum.csv · KFE-071_electrostatic.csv · KFE-071_twdec.csv · KFE-071_powerbalance.csv · KFE-071_architectures.csv · KFE-071_canonical_anchors.csv · KFE-071_gates.csv/.json
figures/  KFE-071_fig1_spectrum.{png,svg} · KFE-071_fig2_electrostatic.{png,svg} · KFE-071_fig3_twdec.{png,svg} · KFE-071_fig4_powerbalance.{png,svg} · KFE-071_figures_index.csv
scripts/  KFE-071_make_figures.py · KFE-071_verify_canon.py · KFE-071_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-071_make_figures.py        # regenerate all four figures from data/
python3 KFE-071_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and MetroVolt) is
the power machine and carries the net-electric story; the breeder (Hyperion) is a separate machine with a fuel mission
and makes no net-electricity claim. Economics is reported separately and is not part of this deposit. The collector,
spectrum and power-balance solves ran on a GPU high-performance-computing campaign; no hardware model or vendor is named,
and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

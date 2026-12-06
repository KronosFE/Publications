# KFE-069: The Neutron-Lean Siting Case for a D–³He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.62.
DOI **10.5281/zenodo.24546885** (supersedes 10.5281/zenodo.22645917).
Authors: P. I. Ford and G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The siting case for the Kronos D–³He tandem-mirror **burner**, built on its neutrons. Where a fusion machine may be
built is decided largely by its neutrons, and the burner is neutron-lean by design so that it can be sited where a
conventional D–T source cannot: one neutron-lean source underwrites two housings, a fixed-defense unit (**Aegis**) and
an urban, demand-adjacent data-centre unit (**MetroVolt**). The D–³He cycle is only predominantly neutron-free. A
residual neutron budget survives from unavoidable D–D reactions and from the D–T self-burn of the tritons those
reactions breed, and this record resolves that budget, fixes it to a self-consistent operating point, and translates it
into a dose at the fence and a mobile radioactive inventory. The burner is the power machine of the Kronos line; the
breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Reference operating point, gates BU-L1-A1 / M-45.** The siting case sits on the frozen burner operating point:
  engineering gain **Q_E 1.318** at fusion power **4298.5 MW**, charged-particle power recovered at a direct-converter
  efficiency **0.70** (design basis; 0.49 floor), behind a **26.49 T** plug coil, with a directly convertible D–³He proton branch at **14.68 MeV**.
- **Resolved neutron budget, gate BV-07.** Only a neutron fraction **f_n 5.44%** (**233.95 MW**) of the power is carried
  by neutrons, a wall-averaged loading of **0.098 MW/m²** over **2378 m²**, one to two orders below a D–T first wall.
  The budget resolves into a hard **14.03 MeV** D–T self-burn line (**140.4 MW**, **60%** of power, **21%** of count)
  and a soft **2.45 MeV** D–D line (**93.5 MW**, **40%** of power, **79%** of count). Both shares follow from a single
  in-situ triton burnup fraction **f_burn 0.263** through the master law P_n = 93.5 [1 + **5.73** f_burn]. The 14 MeV
  minority sets the shield and activation basis.
- **The burn-lean lever, gate AG-CX-16.** Because the hard line is fed by a pumpable species, driving the burnup
  fraction toward zero takes the neutron power to the **93.5 MW** D–D floor, a **60.0%** reduction, for a fusion-power
  penalty of only **4.10%** (**176.0 MW** of a 4298.5 MW total). The ratio is a **14.6:1** lever: the same machine runs
  neutron-richer where siting is permissive and burn-lean where it is not, with no new build.
- **Self-consistent operating point, gate KX-L1-A3-BU.** The budget rests on a plasma solution, not an assumed
  temperature. A bremsstrahlung-plus-three-model-synchrotron radiation-transport closure pins the electron temperature
  at **T_e 89.72 keV** (maximum-Q_E mode) with the plug ambipolar potential **248.75 keV** (e φ_i/T_i **2.764**),
  Z_eff **1.462**, at an effective mirror ratio **4.61**; all three synchrotron models return the same anchors.
- **Shielding and public dose, gate MV-CX-28.** A buildup-corrected point-kernel model meets the **0.11 µSv/h** public
  dose target at 50 m behind **2.80 m** of concrete; a same-power D–T source needs **3.06 m**. The **14.7×** leaner
  source saves only about **26 cm**, because shield thickness is logarithmic in source strength. The operational value
  of neutron-leanness is therefore the low absolute wall loading, not the shield thickness.
- **Mobile tritium source term, gate MV-CX-29.** The licensing basis is the mobile (releasable) inventory, not total
  generation. A residence-time model gives about **3.6 g** at a one-hour processing hold, against about **1 kg** for a
  D–T-class plant, a source term about **275×** smaller. The roughly **32 kg/fpy** of self-generated tritium is a
  strategic co-product feeding the breeder-burner fuel architecture, not the mobile inventory a permit turns on.
- **Two housings, one source.** The fixed-defense (Aegis) and urban (MetroVolt) housings inherit the same budget,
  operating point and source term; each carries a dedicated higher-fidelity dose and activation map as the confirming
  analysis.

## The honest gate
One gate is carried openly. The dose and shield numbers are point-kernel calculations with the buildup factor folded
into an effective attenuation coefficient; they are a sound **basis** for the source term and the shield scaling, but
they do not resolve the capture-gamma field, duct and penetration streaming, or skyshine for a specific housing
geometry. The converged three-dimensional Monte-Carlo activation and dose maps (**BV-08**, **AG-CX-15**) are set up on
the identical source term but are not yet run to statistical convergence; until they close, the housing-specific dose
maps should be read as provisional. The neutron budget itself, being tied to the frozen operating point, is not subject
to this gate.

## Contents of this package
```
KFE-069_README.md             this file
KFE-069_CITATION.cff          machine-readable citation
KFE-069_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-069_RELATED.md            human-readable interlink index
KFE-069_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-069_REPRODUCE.md          environment + step-by-step re-run
KFE-069_DATA_DICTIONARY.md    field definitions for every data file
KFE-069_NOTICE.md             copyright + rights + no-competing-interests
KFE-069_LICENSE               Apache-2.0 (code / scripts)
KFE-069_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-069_CONTACT.md            public contact -> /contact
KFE-069_MANIFEST.txt          file list (generated)
KFE-069_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-069_public_anchors.json
data/     KFE-069_canonical_anchors.csv · KFE-069_budget.csv · KFE-069_masterlaw.csv · KFE-069_shield.csv · KFE-069_tritium.csv · KFE-069_fuelscan.csv · KFE-069_gates.csv/.json
figures/  KFE-069_fig1_budget.{png,svg} · KFE-069_fig2_masterlaw.{png,svg} · KFE-069_fig3_shield.{png,svg} · KFE-069_fig4_tritium.{png,svg} · KFE-069_figures_index.csv
scripts/  KFE-069_make_figures.py · KFE-069_verify_canon.py · KFE-069_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-069_make_figures.py        # regenerate all four figures from data/
python3 KFE-069_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials
resolve in the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and
MetroVolt) is the power machine; the breeder (Hyperion) is a separate machine with a fuel mission and makes no
net-electricity claim. Economics is reported separately and is not part of this deposit. The neutron-transport,
radiation-transport and shielding solves ran on a GPU high-performance-computing campaign; no hardware model or vendor
is named, and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

# KFE-114: Environmental Profile, Accident Analysis and the Tritium Safety Case for a Multi-Kilogram Breeder Plant

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.107.
DOI **10.5281/zenodo.24546966** (supersedes 10.5281/zenodo.22645754).
Authors: P. I. Ford; G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A bounded, end-to-end environmental and safety case for **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder. A safety case names the hazards that actually exist, quantifies each with a defensible model, transports the dominant
one to the fence line, and turns the answer into a decision a regulator can make. The dominant radiological hazard is the
mobilizable tritium inventory; this record fixes the standing pools from the frozen fuel-cycle model, derives the accident source
term as a barrier-attenuated fraction oxidized to tritiated water (HTO), carries it with a ground-level Gaussian plume and the
ICRP HTO dose integral, and solves the dose contour for the US EPA 10 mSv evacuation guide to size the emergency-planning zone.
The secondary hazards, walk-away decay heat, stored energy, activation, waste and the life cycle, are closed at the same design
point.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the frozen v1
deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The hazard and source term (gates BR-CX-17, BR-SX-17).** The mobilizable tritium inventory sets the off-site consequence, not
  the fusion power. The blanket extraction pool is **4.8 g**; the processing in-process inventory is **~675 g** (mostly bound/HT
  behind the detritiated secondary confinement); the startup charge is **~1.07 kg**; the daily burn throughput is **13.1 g/d**
  against a net production of **3.79 kg/yr**. With the specific activity of tritium **3.56e14 Bq/g**, a fully oxidized 4.8 g
  blanket pool is a source term of **1.71e15 Bq**, and a conservative 10% release of the processing inventory (**67.5 g**) is
  **2.40e16 Bq**.
- **Dispersion, dose and the EPZ (this paper).** A ground-level Gaussian plume with Briggs open-country coefficients and the HTO
  dose factor **8.99e-15 Sv per Bq s/m3** give, for the 4.8 g design-basis release under bounding F/2 weather, **18.0 mSv** at
  500 m, **5.21 mSv** at 1 km and **0.92 mSv** at 3 km. Solving for the 10 mSv evacuation guide gives an EPZ of **0.69 km** (F/2)
  and **0.15 km** (D/5); the conservative 67.5 g release reaches **3.62 km** (F/2). Every case is far inside the **16 km** generic
  power-reactor plume EPZ.
- **No meltdown by construction (gate ENV-A3).** The plasma stores only **16.06 MJ** (~3.8 kg TNT-equivalent); the fusion rate
  scales as the product of density, temperature-dependent reactivity and confinement, so loss of any one drives it to zero on the
  confinement timescale.
- **Walk-away decay heat (gates BR-L1-A9, BR-L2-A23).** First-wall specific decay heat **56.0 W/kg** at shutdown, **1.22 W/kg** at
  one year; the ~36 m2 plasma-facing surface rejects it passively at or below 710 C. The <=**62 W/kg** figure is a one-year-cooled
  value, not a t=0 bound.
- **Activation and waste (gates BR-L2-A23, ENV-A2).** First-wall specific activity **2.64e14 Bq/kg** at shutdown to **2.70e7** at
  100 years; the 10 CFR 61 Class-C index stays **<= 2.6e-3** in both zones at all times; the qualified low-activation alloy set has
  a long-lived fraction of exactly zero (composition screen excludes Nb, Zr, Mo). The copper centrepost is the one impurity-limited
  stream, handled as a scheduled consumable within the low-level-waste class (gate BR-SX-11).
- **Permeation and environment (gates BR-L2-A25, ENV-A1, ENV-A4).** First-wall permeation **0.082 g/m2/fpy** (0.52-0.60% of the
  implanted flux), with a required PRF **~2000**; breakthrough time ~**190 s** at 600 K and ~**30 s** at 800 K. Zero direct CO2;
  life-cycle intensity in the published **10-30 gCO2e/kWh** class; fuel demand ~3.16 kg/yr deuterium and ~17.1 kg/yr Li-6.
- **Burner contrast (gate MV-CX-29).** The distinct D-3He tandem-mirror burner is neutron-lean (parasitic neutron fraction
  **5.44%**, an order of magnitude below D-T; Q_E **1.318**, plug field 26.49 T), with a mobile HTO inventory of only **~3.6 g**,
  about **275x** below a D-T machine of comparable output.

## The honest findings
1. **The large-release low-dose footprint (this paper).** The 1 mSv contour for the conservative 67.5 g release under bounding
   weather extends to **39 km**. The low-dose footprint of a large HTO release is not negligible, which is exactly why the design
   minimizes the mobilizable inventory and enforces the permeation and confinement barriers rather than relying on distance.
2. **The bill-of-materials life-cycle inventory (gate ENV-A1).** The embodied-carbon figure is supportable only at
   published-LCA-class fidelity until a bill-of-materials inventory is performed for the actual Kronos design. This is the one
   genuinely open engineering item, stated rather than hidden.

## Contents of this package
```
KFE-114_README.md             this file
KFE-114_CITATION.cff          machine-readable citation
KFE-114_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-114_RELATED.md            human-readable interlink index
KFE-114_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-114_REPRODUCE.md          environment + step-by-step re-run
KFE-114_DATA_DICTIONARY.md    field definitions for every data file
KFE-114_NOTICE.md             copyright + rights + no-competing-interests
KFE-114_LICENSE               Apache-2.0 (code / scripts)
KFE-114_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-114_CONTACT.md            public contact -> /contact
KFE-114_MANIFEST.txt          file list (generated)
KFE-114_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-114_public_anchors.json
data/     KFE-114_canonical_anchors.csv - KFE-114_inventory.csv - KFE-114_dose_distance.csv - KFE-114_epz.csv - KFE-114_activation.csv - KFE-114_gates.csv/.json
figures/  KFE-114_fig1_dose.{png,svg} - KFE-114_fig2_epz.{png,svg} - KFE-114_fig3_activation.{png,svg} - KFE-114_figures_index.csv
scripts/  KFE-114_make_figures.py - KFE-114_verify_canon.py - KFE-114_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-114_make_figures.py        # regenerate all three figures from data/
python3 KFE-114_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or review
meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate serial; the serials resolve in the
Physics De-Risking Register (KFE-001). This is a design-basis safety analysis, not a licensed safety analysis report. The breeder
makes no net-electricity claim, and economics is reported separately and is not part of this deposit. The transport-heavy layers
ran on a GPU high-performance-computing campaign; the analytic source-term, dispersion and walk-away layers were evaluated on an
in-house digital-twin node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**

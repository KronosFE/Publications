# KFE-006, Direct Energy Conversion for a D–³He Tandem-Mirror Burner

**Kronos Fusion Energy, December 2026 Edition (v2).** Canonical number 1.4. Product line: BURNER.

> Direct Energy Conversion for a D–³He Tandem-Mirror Burner: Recovering Charged-Particle Power Directly
> Without a Thermal Cycle.

The flagship physics case for direct energy conversion (DEC) of the Kronos low-neutron D–³He tandem-mirror
burner. Because the exhaust is overwhelmingly charged, its power can be recovered electrostatically, as
electricity, without a thermal cycle on the direct channel. This package is the self-contained, public-safe
data and reproducibility bundle for the record.

- **Authors:** P. I. Ford (ORCID 0000-0003-0395-1752); G. L. Kulcinski (ORCID 0000-0001-5635-4906)
  Kronos Fusion Energy, a family-owned American company.
- **DOI (this version):** 10.5281/zenodo.24546749  ·  **supersedes:** 10.5281/zenodo.22645700
- **License:** code Apache-2.0 (`KFE-006_LICENSE`); data, figures, text CC-BY-4.0 (`KFE-006_LICENSE-DATA`).
- **Code family (KODEX):** https://github.com/KronosFE/kronos-ml

## What this establishes

Of the **4298.5 MW** fusion power at the frozen design point, **94.56 %** leaves as charged particles and only
**233.95 MW** is neutron power, a neutron fraction of **5.44 %**. That charged feedstock is the raw material
for direct conversion. Writing the physics out, the dominant axial-loss channel at reactor temperature
(**T_e = 89.72 keV**) is a directed **electron** stream (**55.5 %** against **44.5 %** directed ion), which
inverts the received birth-spectrum picture and names an open problem no published converter solves. The
direct-converter efficiency is resolved into a ladder, a frozen conservative anchor **0.49**, a Moir–Barr
design value **0.70**, and an ideal ceiling **0.85**, and placed in the recirculating balance: the charged
axial end-loss **P_ax = 2719.7 MW** gives **1903.8 MWe** of direct electric (**54.1 %** of gross, no thermal
cycle), the plant reaches engineering gain **Q_E = 1.318** and net **+850.0 MWe** at the 440 m design unit,
and the net-positive knee sits at **η_dec ≈ 0.52**. The load-bearing result is that direct energy conversion
is a **bounded upside lever**, not the closure mechanism: the plug, not the converter, is the binding gate.

## Contents

```
KFE-006_package/
├── KFE-006_README.md            this file
├── KFE-006_CITATION.cff         how to cite (two authors)
├── KFE-006_metadata.json        DataCite 4.5 subset, relatedIdentifiers
├── KFE-006_RELATED.md           sibling records and what this builds on / feeds into
├── KFE-006_PROVENANCE.md        source of the numbers, codes, validation, firewall, v1->v2 changelog
├── KFE-006_REPRODUCE.md         step-by-step figure + canon regeneration
├── KFE-006_DATA_DICTIONARY.md   field definitions for every data file
├── KFE-006_NOTICE.md            licensing notice + fixed competing-interests line
├── KFE-006_CONTACT.md           public contact channel
├── KFE-006_LICENSE              Apache-2.0 (code)
├── KFE-006_LICENSE-DATA         CC-BY-4.0 (data, figures, text)
├── KFE-006_MANIFEST.txt         generated file list
├── KFE-006_CHECKSUMS.sha256     generated sha256 checksums
├── data/                        canonical anchors, design point, power balance, figure data
├── figures/                     the four figures (PNG + SVG) + figures index
├── inputs/                      the frozen public-canon anchor deck
└── scripts/                     make_figures.py, verify_canon.py, reproduce.ipynb
```

## Quick start

```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-006_make_figures.py        # regenerate figures from data/
python3 KFE-006_verify_canon.py        # confirm public canon present
```

All numerical values are frozen public-canon design-point anchors. This package contains no financial,
supply-chain, or intellectual-property content. v2 is a presentation and packaging release with minor corrections; every public
number is held exactly to the frozen v1 baseline.

# KFE-004, The MetroVolt Data-Center Burner

**Kronos Fusion Energy, December 2026 Edition (v2).** Canonical number 1.2b. Product line: BURNER.

> The MetroVolt Data-Center Burner: Direct-DC Campus Power, Q_E Closure, and the Plug Requirement in a
> Low-Neutron D–³He Tandem Mirror.

The data-center product housing of the low-neutron D–³He tandem-mirror burner. Its direct energy converter
delivers high-voltage direct current natively, the same form a GPU hall consumes, so the plant reaches the
silicon in two-to-three power-conversion stages rather than the four-to-six of a thermal plant feeding an
alternating-current grid. This package is the self-contained, public-safe data and reproducibility bundle for
the record.

- **Authors:** P. I. Ford (ORCID 0000-0003-0395-1752); G. L. Kulcinski (ORCID 0000-0001-5635-4906)
  Kronos Fusion Energy, a family-owned American company.
- **DOI (this version):** 10.5281/zenodo.24546743  ·  **supersedes:** 10.5281/zenodo.22645695
- **License:** code Apache-2.0 (`KFE-004_LICENSE`); data, figures, text CC-BY-4.0 (`KFE-004_LICENSE-DATA`).
- **Code family (KODEX):** https://github.com/KronosFE/kronos-ml

## What this establishes

At the frozen design point the burner reaches a plant energy multiplication **Q_E = 1.318** at **4298.5 MW**
fusion power, of which **4064.6 MW** is charged, direct-convertible power and only **233.95 MW** is neutron
power, a neutron fraction of **5.44 %**. Reduced to the data-center product, the direct-DC path raises the
source-to-chip delivery efficiency from **75.9 %** (conventional AC) to **88.1 %** (DEC-direct medium-voltage
DC), takes the facility from a baseline power-usage effectiveness of **1.35 to 1.17** on its own waste heat,
and licenses against a mobile tritium source term near **3.6 g**, roughly 275 times below a same-power D–T
plant. The record separates, throughout, the **robust** results, which hold regardless of the plug gate (the
neutron source and the whole power-electronics topology), from the **conditional** net-power magnitude. The
single binding physics gate is the end-plug ion-confining potential, **248.75 kV**, a plug-to-central density
ratio of **16**, which a WHAM-scale plug-potential experiment retires. Net export scales on a length ladder
to **+850 MWe** at a reference campus.

## Contents

```
KFE-004_package/
├── KFE-004_README.md            this file
├── KFE-004_CITATION.cff         how to cite (two authors)
├── KFE-004_metadata.json        DataCite 4.5 subset, relatedIdentifiers
├── KFE-004_RELATED.md           sibling records and what this builds on / feeds into
├── KFE-004_PROVENANCE.md        source of the numbers, codes, validation, firewall, v1->v2 changelog
├── KFE-004_REPRODUCE.md         step-by-step figure + canon regeneration
├── KFE-004_DATA_DICTIONARY.md   field definitions for every data file
├── KFE-004_NOTICE.md            licensing notice + fixed competing-interests line
├── KFE-004_CONTACT.md           public contact channel
├── KFE-004_LICENSE              Apache-2.0 (code)
├── KFE-004_LICENSE-DATA         CC-BY-4.0 (data, figures, text)
├── KFE-004_MANIFEST.txt         generated file list
├── KFE-004_CHECKSUMS.sha256     generated sha256 checksums
├── data/                        canonical anchors, design point, power balance, product metrics, figure data
├── figures/                     the four figures (PNG + SVG) + figures index
├── inputs/                      the frozen public-canon anchor deck
└── scripts/                     make_figures.py, verify_canon.py, reproduce.ipynb
```

## Quick start

```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-004_make_figures.py        # regenerate figures from data/
python3 KFE-004_verify_canon.py        # confirm public canon present, competing-interests line exact
```

All numerical values are frozen public-canon design-point anchors. This package contains no financial,
supply-chain, or intellectual-property content. v2 is a presentation and packaging release with minor corrections; every public
number is held exactly to the frozen v1 baseline.

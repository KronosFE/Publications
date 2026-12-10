# KFE-003, The Aegis Forward-Base Burner

**Kronos Fusion Energy, December 2026 Edition (v2).** Canonical number 1.2a. Product line: BURNER.

> The Aegis Forward-Base Burner: Q_E Closure, Plug Requirement, and Mirror Confinement in an Islanded
> Low-Neutron D–³He Tandem Mirror.

A fixed, hardened, grid-independent installation that turns a low-neutron D–³He tandem-mirror burner into
firm islanded electrical power for a forward site, with no fuel convoy. This package is the self-contained,
public-safe data and reproducibility bundle for the record.

- **Authors:** P. I. Ford (ORCID 0000-0003-0395-1752); G. L. Kulcinski (ORCID 0000-0001-5635-4906)
  Kronos Fusion Energy, a family-owned American company.
- **DOI (this version):** 10.5281/zenodo.24546742  ·  **supersedes:** 10.5281/zenodo.22645693
- **License:** code Apache-2.0 (`KFE-003_LICENSE`); data, figures, text CC-BY-4.0 (`KFE-003_LICENSE-DATA`).
- **Code family (KODEX):** https://github.com/KronosFE/kronos-ml

## What this establishes

At the frozen design point the 440 m reference core reaches an engineering gain **Q_E = 1.318** at **4298.5 MW** fusion
power, of which **3868.0 MW** is charged power and only **233.95 MW** is neutron power, a neutron fraction of
**5.44 %**. The record separates, throughout, the **robust** low-neutron and siting performance (independent
of the plug) from the **conditional** net-power performance. The single binding physics gate is the end-plug
ion-confining potential, **248.75 keV**, a plug-to-central density ratio of **16**, which a WHAM-scale
plug-potential experiment retires. Its net is **+850.0 MWe** (3522.0 MWe gross, 2672.0 MWe recirculated). The 55 m Aegis forward-base housing of the same core closes at Q_E **1.309** on **537.3 MW** for a firm islanded net of **+104.2 MWe**.

## Contents

```
KFE-003_package/
├── KFE-003_README.md            this file
├── KFE-003_CITATION.cff         how to cite (two authors)
├── KFE-003_metadata.json        DataCite 4.5 subset, relatedIdentifiers
├── KFE-003_RELATED.md           sibling records and what this builds on / feeds into
├── KFE-003_PROVENANCE.md        source of the numbers, codes, validation, firewall, v1->v2 changelog
├── KFE-003_REPRODUCE.md         step-by-step figure + canon regeneration
├── KFE-003_DATA_DICTIONARY.md   field definitions for every data file
├── KFE-003_NOTICE.md            licensing notice + fixed competing-interests line
├── KFE-003_CONTACT.md           public contact channel
├── KFE-003_LICENSE              Apache-2.0 (code)
├── KFE-003_LICENSE-DATA         CC-BY-4.0 (data, figures, text)
├── KFE-003_MANIFEST.txt         generated file list
├── KFE-003_CHECKSUMS.sha256     generated sha256 checksums
├── data/                        canonical anchors, design point, power balance, figure data
├── figures/                     the four figures (PNG + SVG) + figures index
├── inputs/                      the frozen public-canon anchor deck
└── scripts/                     make_figures.py, verify_canon.py, reproduce.ipynb
```

## Quick start

```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-003_make_figures.py        # regenerate figures from data/
python3 KFE-003_verify_canon.py        # confirm public canon present, no forbidden value
```

All numerical values are frozen public-canon design-point anchors. This package contains no financial,
supply-chain, or intellectual-property content. v2 is a presentation and packaging release with minor corrections; every public
number is held exactly to the frozen v1 baseline.

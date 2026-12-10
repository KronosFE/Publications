# KFE-008: The Kronos Strategic-Materials Platform

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.1.
DOI **10.5281/zenodo.24546751** (supersedes 10.5281/zenodo.22645764).
Authors: P. I. Ford, R. J. Weggel, C. F. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The integrated overview of the Kronos platform: not one machine but **two run as a pair**, with one frozen
physics record. A compact spherical-tokamak **breeder** (Hyperion) makes strategic materials; a
deuterium-helium-3 tandem-mirror **burner** (Aegis and MetroVolt) makes power. The paper assembles the whole
architecture into a single formal treatment, derives the two power balances and the tritium-breeding ladder,
and gives the mathematics of the object that links the two machines without closing between them, the
**helium-3 flywheel**.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly
to the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Breeder:** gain **Q = 3.076** at fusion power **85.04 MW**, plasma current 9.66 MA behind a **16.84 T**
  centrepost; about 80% of fusion energy leaves as 14 MeV neutrons.
- **Tritium ladder:** net TBR from 0.742 (as-drawn) to **1.42** (advanced blanket); self-sufficiency cleared
  at 1.05. Per-unit surplus 0.89 to 3.82 kg-T/yr via the surplus law at a 4.78 kg-T/yr burn.
- **The helium-3 flywheel:** banked tritium decays to He-3 with a **12.32-year half-life**, so the co-product
  is released only over an e-folding time **tau = 17.8 years**. In-situ harvest about 154 g/yr per unit.
- **The lunar gate:** a burner demands **170.2 kg** of He-3 per full-power year; matching it from decay needs
  **45 to 192 breeders per burner** (about 85 even at the 1.42 ceiling). Indigenous He-3 does not fuel a
  burner fleet and is lunar-gated around 2038 to 2040; the breeder's He-3 is a strategic co-product, not fuel.
- **Burner:** engineering gain **Q_E = 1.318** with P(Q_E>1) = 1.0 over a 40,000-sample Monte-Carlo; neutron
  fraction **5.44%**; direct-converter efficiency 0.49 behind a distinct **26.49 T** plug coil. The one
  residual physics gate is the plug density ratio n_p/n_c = 16 (floor 13.97), giving phi_i = 248.7 keV.
- **Two magnets, one basis:** the 16.84 T breeder centrepost and the 26.49 T burner plug coil share a REBCO
  basis but are physically distinct and never conflated.

## Contents of this package
```
KFE-008_README.md             this file
KFE-008_CITATION.cff          machine-readable citation (3 authors)
KFE-008_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-008_RELATED.md            human-readable interlink index
KFE-008_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-008_REPRODUCE.md          environment + step-by-step re-run
KFE-008_DATA_DICTIONARY.md    field definitions for every data file
KFE-008_NOTICE.md             copyright + rights + no-competing-interests
KFE-008_LICENSE               Apache-2.0 (code / scripts)
KFE-008_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-008_CONTACT.md            public contact -> /contact
KFE-008_MANIFEST.txt          file list (generated)
KFE-008_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-008_public_anchors.json
data/     KFE-008_canonical_anchors.csv - KFE-008_gates.csv/.json - KFE-008_breeding_ladder.csv - KFE-008_flywheel.csv - KFE-008_fleet_ratio.csv
figures/  KFE-008_fig1_breeding_ladder.{png,svg} - KFE-008_fig2_fleet_ratio.{png,svg} - KFE-008_figures_index.csv
scripts/  KFE-008_make_figures.py - KFE-008_verify_canon.py - KFE-008_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-008_make_figures.py        # regenerate both figures from data/
python3 KFE-008_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property
content, and no legal or review meta. All numerical values are frozen public-canon design-point anchors, each
carrying its gate serial; the serials resolve in the Physics De-Risking Register (KFE-001). No product is
claimed demonstrated-closed, and economics is reported separately and is not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

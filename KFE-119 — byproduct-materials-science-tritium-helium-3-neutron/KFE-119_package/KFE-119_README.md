# KFE-119: Byproduct-Materials Science of the Tritium and Helium-3 Inventory as Neutron-Economy Science

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.112.
DOI **10.5281/zenodo.24613592**.
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
An **original** record that treats the bred-tritium and decay-helium-3 inventory of the **Hyperion** breeder as
**neutron-economy science**, on established public nuclear data. A breeder is first a 14.1 MeV neutron source, and each
source neutron is the currency of the fuel cycle: captured on lithium it breeds a triton. The record lays out the breeding
reactions that write the ledger, the rule that the tritium breeding ratio must exceed one for self-sufficiency, the tritium
decay that rewrites a held inventory into helium-3 at about 5.5 percent per year, and the honest fact that helium-3 is a
neutron-economy actor and an accounting quantity, never a product.

This is a **public-baseline** record. Every quantitative value is either established public nuclear data cited to its
library, or a clearly-labelled estimate from public data. **No Kronos-specific tritium inventory or breeding ratio is
measured or claimed anywhere.** Helium-3 and tritium are treated as neutron-economy science, never as a product, commodity,
or revenue stream.

## The headline points
- **One source neutron is the currency.** At the public canon design point Hyperion runs fusion power **85.04 MW** at gain
  **3.076** and plasma current **9.66 MA**; about **0.800** of the fusion power (**67.79 MW**) leaves as **14.1 MeV** DT
  neutrons, of order **3e19** per second. Each neutron can be spent once (BR-OUT-3).
- **Lithium writes the ledger.** The exothermic **6Li(n,alpha)T** (**+4.78 MeV**, about **940 b** thermal, 1/v) breeds at any
  energy; the fast **7Li(n,n'alpha)T** opens above a **2.47 MeV** threshold, reaches about **0.3 b** near 14 MeV, and returns
  its neutron to the economy (ENDF/B-VIII.0, IAEA standards).
- **The economy must close above one.** The tritium breeding ratio must exceed one, which makes neutron multiplication
  (**(n,2n)** on beryllium or lead) mandatory; the required ratio is about **1.05 to 1.15** in the open literature to cover
  decay, holdup and reserve (Abdou, Sawan-Abdou).
- **A held inventory rewrites itself.** Tritium beta-decays to stable helium-3 with a **12.32 yr** half-life and an **18.6 keV**
  endpoint, so about **5.5 percent** of a held inventory converts to helium-3 each year; after one half-life it is half
  helium-3 (NNDC, DDEP, NIST).
- **Helium-3 is an actor, not a product.** Its thermal **3He(n,p)T** cross section is about **5330 b** (**+0.764 MeV**), so
  under a neutron flux it reverts to tritium. Helium-3 is the stable record of a decay the cycle works to minimise, never a
  resource the programme can draw on.

## The honest gate
No Kronos inventory, breeding ratio or doubling time is measured or claimed. The reactions, the decay and the
breeding-ratio requirement are public physics; the neutron-economy budget (Figure 2) is a clearly-labelled illustrative
schematic from the open literature, not a Kronos value. The central scientific tension, that the achievable and required
breeding ratios sit close together so self-sufficiency must be engineered, is carried openly. Absolute inventories,
economics and siting are programme-level matters outside this deposit.

## Contents of this package
```
KFE-119_README.md             this file
KFE-119_CITATION.cff          machine-readable citation
KFE-119_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-119_RELATED.md            human-readable interlink index
KFE-119_PROVENANCE.md         sources, grounding, validation standard
KFE-119_REPRODUCE.md          environment + step-by-step re-run
KFE-119_DATA_DICTIONARY.md    field definitions for every data file
KFE-119_NOTICE.md             copyright + rights + no-competing-interests
KFE-119_LICENSE               Apache-2.0 (code / scripts)
KFE-119_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-119_CONTACT.md            public contact -> /contact
KFE-119_MANIFEST.txt          file list (generated)
KFE-119_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-119_public_anchors.json
data/     KFE-119_canonical_anchors.csv · KFE-119_xsec.csv · KFE-119_ingrowth.csv · KFE-119_budget.csv · KFE-119_decay.csv · KFE-119_gates.csv/.json
figures/  KFE-119_fig1_xsec.{png,svg} · KFE-119_fig3_ingrowth.{png,svg} · KFE-119_fig2_budget.{png,svg} · KFE-119_figures_index.csv
scripts/  KFE-119_make_figures.py · KFE-119_verify_canon.py · KFE-119_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-119_make_figures.py        # regenerate all three figures from data/
python3 KFE-119_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or
review meta. The Kronos performance values are frozen public-canon anchors, each carrying its serial; the breeder serials
resolve in the Physics De-Risking Register (KFE-001). All nuclear data are established public values cited to ENDF/B-VIII.0,
the IAEA neutron cross-section standards, and the NNDC and DDEP decay evaluations. The breeder (Hyperion) is the machine
whose neutron economy this ledger accounts for, with a fuel mission and no net-electricity claim. No tritium inventory or
breeding ratio for any Kronos machine is measured or claimed, and absolute inventories, economics and siting are reported
separately and are not part of this deposit. Helium-3 and tritium are treated as neutron-economy science, never a product.

Contact: **https://www.kronosfusionenergy.com/contact**

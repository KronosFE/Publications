# KFE-117: Therapeutic-Radionuclide Production (Lu-177 and Cu-67 Precursors) in a Fusion-Neutron Field

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.110.
DOI **10.5281/zenodo.24613588**.
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
An **original** record that sets out, on established public nuclear data, how the **Hyperion** breeder as a 14.1 MeV neutron
source can supply the precursors to two leading therapeutic radionuclides, **lutetium-177** and **copper-67**. Each isotope is
a theranostic: it pairs a short-range therapeutic beta with an imaging gamma, so the same chemistry both treats and images.
Copper-67 follows the fast route 67Zn(n,p)67Cu; lutetium-177 follows the thermal capture routes 176Lu(n,gamma)177Lu (direct)
and 176Yb(n,gamma)177Yb -> 177Lu (indirect). The record lays out the reaction channels, a conceptual target picture, the
theranostic decay schemes, and the honest limits of specific activity, radionuclidic purity and separation chemistry.

This is a **public-baseline** record. Every quantitative value is either established public nuclear data cited to its library,
or a clearly-labelled order-of-magnitude estimate from public data. **No Kronos-specific production rate is measured or claimed
anywhere.**

## The headline points
- **A bright 14 MeV neutron source.** At the public canon design point Hyperion runs fusion power **85.04 MW** at gain
  **3.076** and plasma current **9.66 MA**; about **0.800** of the fusion power (**67.79 MW**) leaves as **14.1 MeV** DT
  neutrons, an order of **3e19** per second (an order-of-magnitude figure from public canon, not a measured yield; BR-OUT-3).
- **Copper-67 is a genuinely fast-neutron route.** 67Zn(n,p)67Cu rises to a about **44 mb** at 14.1 MeV and about 48 mb near 16 to 18 MeV,
  so the DT neutron at 14.1 MeV sits high on the rise; the same reaction is only about **0.9 mb** averaged over a fission spectrum, so a
  reactor is a poor driver. The product is no-carrier-added copper-67 (ENDF/B-VIII.0, IRDFF-II).
- **Lutetium-177 is a thermal-capture route, with a real trade.** Direct 176Lu(n,gamma)177Lu has a very large thermal cross
  section of about **2090 b** but is carrier-added and co-produces the long-lived 177mLu isomer (160.4 d); indirect
  176Yb(n,gamma)177Yb (about **2.4 b**) beta-decays via 177Yb (1.9 h) to no-carrier-added, high-specific-activity 177Lu free
  of 177mLu (ENDF/B-VIII.0, NNDC).
- **A breeder blanket spans the spectrum both routes need.** A breeding blanket moderates and multiplies neutrons by design,
  so it offers a fast flux near the first wall for the (n,p) route and a moderated thermal flux deeper in for the (n,gamma)
  routes. Both isotope streams are co-products of the neutron economy that breeds fuel, never a net-electricity claim.
- **Both products are theranostic.** Lutetium-177 (**6.647 d**) to stable Hf-177 emits a therapeutic beta and 208.4 and
  112.9 keV imaging gammas; copper-67 (**61.83 h**) to stable Zn-67 emits a therapeutic beta and a 184.6 keV imaging gamma at
  about 48.7 percent, and pairs with the Cu-64 PET partner (NNDC, DDEP).
- **A conceptual copper-67 yield.** From A_sat = N sigma phi, a 100 g enriched 67Zn target (about 9e23 atoms) at an
  illustrative fast flux of order **1e13 to 1e14** with sigma about 44 mb gives of order **10 to 100 Ci** per 100 g; a one-week
  irradiation reaches about **0.85** of saturation. A clearly-labelled conceptual estimate, not a measured yield and not a
  plant capacity.

## The honest limits
The direct 176Lu route is carrier-added, of lower specific activity, and co-produces the long-lived 177mLu impurity; the
no-carrier-added 176Yb route needs a very high thermal flux (small cross section) and a demanding lutetium-from-ytterbium
separation; the achievable thermal flux in a moderated blanket position is the real constraint on the lutetium yield. Copper-67
needs a routine copper-from-zinc separation. Target heat removal, moderated-position design and enriched-target recovery are
conceptual engineering items. Absolute capacity, economics and siting are programme-level matters outside this deposit.

## Contents of this package
```
KFE-117_README.md             this file
KFE-117_CITATION.cff          machine-readable citation
KFE-117_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-117_RELATED.md            human-readable interlink index
KFE-117_PROVENANCE.md         sources, grounding, validation standard
KFE-117_REPRODUCE.md          environment + step-by-step re-run
KFE-117_DATA_DICTIONARY.md    field definitions for every data file
KFE-117_NOTICE.md             copyright + rights + no-competing-interests
KFE-117_LICENSE               Apache-2.0 (code / scripts)
KFE-117_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-117_CONTACT.md            public contact -> /contact
KFE-117_MANIFEST.txt          file list (generated)
KFE-117_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-117_public_anchors.json
data/     KFE-117_canonical_anchors.csv - KFE-117_xsec.csv - KFE-117_routes.csv - KFE-117_decay.csv - KFE-117_yield.csv - KFE-117_gates.csv/.json
figures/  KFE-117_fig1_cu67_xsec.{png,svg} - KFE-117_fig2_lu177_routes.{png,svg} - KFE-117_fig3_cu67_yield.{png,svg} - KFE-117_figures_index.csv
scripts/  KFE-117_make_figures.py - KFE-117_verify_canon.py - KFE-117_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-117_make_figures.py        # regenerate all three figures from data/
python3 KFE-117_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or
review meta. The Kronos performance values are frozen public-canon anchors, each carrying its serial; the breeder serials
resolve in the Physics De-Risking Register (KFE-001). All nuclear data are established public values cited to ENDF/B-VIII.0,
the IRDFF-II dosimetry library, the IAEA evaluations, and the NNDC and DDEP decay data. The breeder (Hyperion) is the machine
whose neutron economy co-produces this isotope stream, with a fuel mission and no net-electricity claim. No production rate for
any Kronos machine is measured or claimed, and absolute plant capacity, economics and siting are reported separately and are
not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

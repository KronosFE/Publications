# KFE-122: Cobalt-60 and Industrial / Sterilization Isotope Production in a Fusion-Neutron Field

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.115.
DOI **10.5281/zenodo.24613600**.
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
An **original** record that sets out, on established public nuclear data, where a compact fusion neutron source fits for
producing **cobalt-60** and related industrial and sterilization radionuclides, with the **Hyperion** breeder as a 14.1 MeV
neutron source. Cobalt-60 is the workhorse of industrial gamma processing: it sterilizes a large share of the world's
single-use medical devices, treats food, cross-links polymers and radiographs welds, through two penetrating gamma rays at
1.173 and 1.332 MeV from a 5.27-year source. It is made by thermal-neutron capture, 59Co(n,gamma)60Co, on monoisotopic
cobalt. The record lays out the reaction channel, the honest spectrum mismatch, a conceptual moderated target, the gamma
output and its industrial use, and the related capture-made industrial isotopes.

This is a **public-baseline** record. Every quantitative value is either established public nuclear data cited to its
library, or a clearly-labelled order-of-magnitude estimate from public data. **No Kronos-specific production rate is
measured or claimed anywhere.**

## The headline points
- **A bright 14 MeV neutron source.** At the public canon design point Hyperion runs fusion power **85.04 MW** at gain
  **3.076** and plasma current **9.66 MA**; about **0.800** of the fusion power (**67.79 MW**) leaves as **14.1 MeV** DT
  neutrons. Dividing 85.04 MW by 17.59 MeV per DT reaction gives of order **3e19** neutrons per second, an order-of-magnitude
  figure that follows directly from public canon and is not a measured yield (BR-OUT-3).
- **Cobalt-60 is a thermal-capture product, so the field must be moderated.** This is the central honest point and the
  opposite of the fast-reaction isotope case. The reaction **59Co(n,gamma)60Co** has a thermal cross section of about
  **37.2 b** and a resonance integral of about **74 b**, but it falls to of order **1 mb** at 14 MeV; a fusion-driven route
  must place the cobalt in a moderated, thermalized region (ENDF/B-VIII.0; Mughabghab).
- **The capture route is textbook, large and clean.** Natural cobalt is **100%** the single stable isotope **59Co**, so no
  competing target isotope and no enrichment; this is why cobalt is also the standard neutron-fluence monitor.
- **The product gammas are the industrial workhorse.** Cobalt-60 (**5.27 yr**) emits a two-gamma cascade at **1.173** and
  **1.332 MeV**, essentially one of each per decay, mean about 1.25 MeV, to stable nickel-60 (NNDC, DDEP).
- **Fission-free and co-produced.** The capture route uses no uranium and makes no fission products; caesium-137, the other
  common industrial gamma source, is a fission product with no capture route, so a fission-free source cannot make it.
- **A conceptual buildup.** From A(t) = N sigma phi (1 - e^-lambda t), a cobalt target at an illustrative moderated thermal
  flux of order **1e14** reaches of order **200 Ci/g** after a two-year irradiation, far below the carrier-free ceiling of
  about **1130 Ci/g**, because the 5.27-year half-life makes buildup slow. A clearly-labelled conceptual estimate.

## The honest limit
The reaction is a thermal one, so the fast fusion spectrum is the wrong spectrum and the route lives on moderation; the
achievable thermal flux in a moderated fusion field is more modest than in a dedicated high-flux reactor; the 5.27-year
half-life makes specific activity accrue only over a long irradiation; and because cobalt is monoisotopic the product is
always carrier-added, with its specific activity set by fluence and ultimately capped by burnup of the product. A moderated
target station that suppresses the parasitic 59Co(n,2n)58Co channel and removes the deposited heat is a conceptual
engineering item.

## Contents of this package
```
KFE-122_README.md             this file
KFE-122_CITATION.cff          machine-readable citation
KFE-122_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-122_RELATED.md            human-readable interlink index
KFE-122_PROVENANCE.md         sources, grounding, validation standard
KFE-122_REPRODUCE.md          environment + step-by-step re-run
KFE-122_DATA_DICTIONARY.md    field definitions for every data file
KFE-122_NOTICE.md             copyright + rights + no-competing-interests
KFE-122_LICENSE               Apache-2.0 (code / scripts)
KFE-122_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-122_CONTACT.md            public contact -> /contact
KFE-122_MANIFEST.txt          file list (generated)
KFE-122_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-122_public_anchors.json
data/     KFE-122_canonical_anchors.csv · KFE-122_xsec.csv · KFE-122_routes.csv · KFE-122_decay.csv · KFE-122_buildup.csv · KFE-122_gates.csv/.json
figures/  KFE-122_fig1_xsec.{png,svg} · KFE-122_fig2_routes.{png,svg} · KFE-122_fig3_buildup.{png,svg} · KFE-122_figures_index.csv
scripts/  KFE-122_make_figures.py · KFE-122_verify_canon.py · KFE-122_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-122_make_figures.py        # regenerate all three figures from data/
python3 KFE-122_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or
review meta. The Kronos performance values are frozen public-canon anchors, each carrying its serial; the breeder serials
resolve in the Physics De-Risking Register (KFE-001). All nuclear data are established public values cited to ENDF/B-VIII.0,
the IRDFF-II dosimetry library, the Atlas of Neutron Resonances, and the NNDC and DDEP decay data. The breeder (Hyperion) is
the machine whose neutron economy co-produces this isotope stream, with a fuel mission and no net-electricity claim. No
cobalt-60 production rate for any Kronos machine is measured or claimed, and absolute plant capacity, economics and siting
are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

# KFE-121: Fusion-Neutron Routes to Targeted Alpha-Therapy Precursors (Ac-225 and Ra-223)

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.114.
DOI **10.5281/zenodo.24613596**.
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
An **original** record that sets out, on established public nuclear data, fission-free routes to the two clinical
targeted-alpha-therapy precursors actinium-225 and radium-223, driven by the **Hyperion** breeder as a 14.1 MeV neutron
source. Targeted alpha therapy delivers short-range, high-LET alpha particles to cancer cells; the two precursors are in
chronic short supply, actinium-225 from a finite legacy thorium-229 stock and radium-223 from a reactor-fed generator. This
record lays out the relevant public reaction channels, the spectrum fork on a single radium-226 feedstock, a conceptual target
and irradiation picture, the two decay chains, and the honest limitation that the actinium-225 route co-makes a long-lived
actinium-227 isotopic impurity.

This is a **public-baseline** record. Every quantitative value is either established public nuclear data cited to its library,
or a clearly-labelled order-of-magnitude estimate from public data. **No Kronos-specific production rate is measured or claimed
anywhere.**

## The headline points
- **A bright 14 MeV neutron source.** At the public canon design point Hyperion runs fusion power **85.04 MW** at gain **3.076**
  and plasma current **9.66 MA**; about **0.800** of the fusion power (**67.79 MW**) leaves as **14.1 MeV** DT neutrons.
  Dividing 85.04 MW by 17.59 MeV per DT reaction gives of order **3e19** neutrons per second, an order-of-magnitude figure that
  follows directly from public canon and is not a measured yield (BR-OUT-3).
- **The (n,2n) route opens only above a fast threshold.** The reaction **226Ra(n,2n)225Ra** has a threshold near **6.4 MeV**,
  the neutron separation energy of radium-226, and a broad cross-section maximum of order **2 b** between 9 and 13 MeV
  (TENDL-2021, JENDL-4.0); the DT neutron at 14.1 MeV sits in the strong part of the curve, a region thermal reactors cannot
  reach.
- **One feedstock, two alpha emitters.** On the same radium-226, thermal capture **226Ra(n,gamma)227Ra** at **12.8 b**
  (resonance integral 281.9 b) makes 227Ra then the **227Ac/227Th/223Ra** generator for radium-223, while fast (n,2n) makes
  225Ra (14.9 d) then actinium-225 (**9.92 d**). The neutron spectrum selects the product.
- **The therapeutic payload is a four-alpha cascade.** Actinium-225 (9.92 d) and radium-223 (**11.43 d**) each emit four net
  alpha particles of range about 0.04 to 0.1 mm and high LET; the actinium-225 daughter bismuth-213 (45.6 min) is itself a TAT
  nuclide, and radium-223 carries about **95.3%** of its decay energy as alpha (NNDC, DDEP).
- **A conceptual saturation yield.** From A_sat = N sigma phi, a 1 g radium-226 target (about 2.7e21 atoms) at an illustrative
  fast flux of order **1e14** with sigma about 1.5 b gives a 225Ra saturation activity of order **400 GBq** (about 11 Ci) per
  gram, scaling linearly with flux. A clearly-labelled conceptual estimate, not a measured yield and not a plant capacity.

## The honest limit
The actinium-225 route co-makes the long-lived isotopic impurity **actinium-227** (21.77 yr) through the capture branch
226Ra(n,gamma)227Ra to 227Ac; because it is the same element it cannot be separated chemically. A hard 14 MeV spectrum favours
(n,2n) over capture and so suppresses the 227Ac fraction, but does not remove it, and radium-226 also has a non-negligible
fast-fission cross section above about 1 MeV. Radium-226 is itself an intensely radioactive 1600 yr alpha emitter with a gaseous
radon-222 daughter, so radium targetry, the Ac/Ra and generator separations, and 226Ra recovery are conceptual engineering
items; the radium-223 capture branch prefers a moderated field, where a bare fast source has no special advantage.

## Contents of this package
```
KFE-121_README.md             this file
KFE-121_CITATION.cff          machine-readable citation
KFE-121_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-121_RELATED.md            human-readable interlink index
KFE-121_PROVENANCE.md         sources, grounding, validation standard
KFE-121_REPRODUCE.md          environment + step-by-step re-run
KFE-121_DATA_DICTIONARY.md    field definitions for every data file
KFE-121_NOTICE.md             copyright + rights + no-competing-interests
KFE-121_LICENSE               Apache-2.0 (code / scripts)
KFE-121_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-121_CONTACT.md            public contact -> /contact
KFE-121_MANIFEST.txt          file list (generated)
KFE-121_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-121_public_anchors.json
data/     KFE-121_canonical_anchors.csv · KFE-121_xsec.csv · KFE-121_branch.csv · KFE-121_routes.csv · KFE-121_decay.csv · KFE-121_yield.csv · KFE-121_gates.csv/.json
figures/  KFE-121_fig1_xsec.{png,svg} · KFE-121_fig2_branch.{png,svg} · KFE-121_fig3_yield.{png,svg} · KFE-121_figures_index.csv
scripts/  KFE-121_make_figures.py · KFE-121_verify_canon.py · KFE-121_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-121_make_figures.py        # regenerate all three figures from data/
python3 KFE-121_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or
review meta. The Kronos performance values are frozen public-canon anchors, each carrying its serial; the breeder serials
resolve in the Physics De-Risking Register (KFE-001). All nuclear data are established public values cited to the ENDF/B,
TENDL-2021 and JENDL-4.0 evaluations, the IAEA libraries, and the NNDC and DDEP decay data. The breeder (Hyperion) is the
machine whose neutron economy co-produces this precursor stream, with a fuel mission and no net-electricity claim. No
actinium-225 or radium-223 production rate for any Kronos machine is measured or claimed, and absolute plant capacity, economics
and siting are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

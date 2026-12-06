# KFE-124: Target Design and Radiochemical Separation for Fusion-Neutron Isotope Production

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.117.
DOI **10.5281/zenodo.24613604**.
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
An **original** methods record that sets out, on established public engineering and radiochemistry, how the fusion-neutron
isotope routes of this series are built and finished: the target materials and geometry, the irradiation and heat-removal
considerations, and the established post-irradiation radiochemical separation methods for the key products. A production
reaction is necessary but not sufficient for a radionuclide; the target has to survive the fast-neutron field and the heat
deposited in it, and the product has to be recovered at a usable purity. The **Hyperion** breeder is used throughout
strictly as a 14.1 MeV neutron source.

This is a **public-baseline** record. Every quantitative value is either established public engineering and radiochemistry
cited to its source, or a clearly-labelled closed-form estimate from public physics. **No Kronos-specific target performance
or separation yield is measured or claimed anywhere.**

## The headline points
- **Established target forms cover every route.** Metal foils and discs (molybdenum, zinc, cobalt), pressed and sintered
  oxide pellets (ytterbium, lutetium), and encapsulated radium or thorium forms (the actinides), all clad and encapsulated in
  a cooled holder (IAEA target-technology practice).
- **Enrichment raises the rate and suppresses competing channels.** The target is isotopically enriched (for example 100Mo,
  176Yb or 176Lu, 68Zn), which makes the feedstock valuable and sets the requirement to recover and recycle it.
- **Three mature separation families cover the products.** Ion-exchange chromatography, solvent extraction, and
  resin-supported extraction chromatography (DGA, TRU, UTEVA, LN resins), with per-process decontamination factors of order
  **10^2 to 10^6**; counter-current and multistage operation raise the overall factor.
- **Same-element products need no elemental separation.** Molybdenum-99 in molybdenum (delivered through its technetium
  generator) and cobalt-60 in cobalt (encapsulated); copper from zinc, lutetium from ytterbium and actinium from radium and
  thorium do require separation.
- **The processing-time penalty is set by the half-life.** The surviving fraction is one half raised to the processing time
  over the half-life, so technetium-99m (65.94 h parent, 6.01 h) needs fast chemistry while lutetium-177 (6.647 d),
  copper-67 (61.83 h), the actinium-225 (9.92 d) and radium-223 (11.43 d) precursors and cobalt-60 (5.271 yr) carry little or
  no penalty.

## The honest limits
Two engineering items are genuinely open at a public-baseline level and are carried as such. **Target heat removal** under a
high fast flux is conduction-limited (delta T = q''' L^2 / 2k), so thin, conductive targets are preferred; the
station-specific heating and the resulting target are programme-level. **Feedstock recovery and hot-cell handling**, the
recovery and recycle of the enriched feedstock and the remote, alpha-contained separations the actinide routes require, are
established industry engineering but a Kronos-specific design task. Absolute capacity, economics and siting are reported
separately (KFE-125).

## Contents of this package
```
KFE-124_README.md             this file
KFE-124_CITATION.cff          machine-readable citation
KFE-124_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-124_RELATED.md            human-readable interlink index
KFE-124_PROVENANCE.md         sources, grounding, validation standard
KFE-124_REPRODUCE.md          environment + step-by-step re-run
KFE-124_DATA_DICTIONARY.md    field definitions for every data file
KFE-124_NOTICE.md             copyright + rights + no-competing-interests
KFE-124_LICENSE               Apache-2.0 (code / scripts)
KFE-124_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-124_CONTACT.md            public contact -> /contact
KFE-124_MANIFEST.txt          file list (generated)
KFE-124_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-124_public_anchors.json
data/     KFE-124_canonical_anchors.csv · KFE-124_targets.csv · KFE-124_heat.csv · KFE-124_separation.csv · KFE-124_decaytime.csv · KFE-124_gates.csv/.json
figures/  KFE-124_fig1_target.{png,svg} · KFE-124_fig2_heat.{png,svg} · KFE-124_fig3_separation.{png,svg} · KFE-124_fig4_decaytime.{png,svg} · KFE-124_figures_index.csv
scripts/  KFE-124_make_figures.py · KFE-124_verify_canon.py · KFE-124_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-124_make_figures.py        # regenerate all three figures from data/
python3 KFE-124_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or
review meta. The Kronos performance values are frozen public-canon anchors, each carrying its serial; the breeder serials
resolve in the Physics De-Risking Register (KFE-001). All half-lives are established public values from the NNDC and DDEP
decay evaluations, and the target and separation methods are established public radioisotope-production and radiochemistry
(IAEA target-technology and production manuals; the Horwitz extraction-chromatography resin work; standard radiochemistry
references). The breeder (Hyperion) is used strictly as a 14.1 MeV neutron source, with a fuel mission and no net-electricity
claim. No target performance or separation yield for any Kronos machine is measured or claimed, and absolute production
capacity, economics and siting are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

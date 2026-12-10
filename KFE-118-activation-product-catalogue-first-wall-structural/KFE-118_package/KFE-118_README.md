# KFE-118: An Activation-Product Catalogue of First-Wall and Structural Materials under 14 MeV Loading

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.111.
DOI **10.5281/zenodo.24613590**.
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
An **original** record that catalogues, on established public nuclear data, the activation products formed in the common
first-wall and structural material classes under the 14 MeV neutron field of the **Hyperion** breeder. A fusion machine pays
for its neutrons in the activation of the materials that catch them, and the design question is which radionuclides form, how
long they persist, and what they set for handling and for waste. This record lays out the dominant reaction channels, the key
radionuclides with their half-lives and gamma lines, the shutdown-dose relay as a component cools, and the few long-lived
nuclides that decide the waste class.

This is a **public-baseline** record. Every quantitative value is either established public nuclear data cited to its library,
or a clearly-labelled illustrative figure from the public fusion-materials literature. **No Kronos-specific component activation
inventory is computed or claimed anywhere**, because that depends on the exact spectrum, fluence, irradiation history and
trace-element composition of each component, which lie outside a public record.

## The headline points
- **A 14 MeV loading field.** At the public canon design point Hyperion runs fusion power **85.04 MW** at gain **3.076** and
  plasma current **9.66 MA**; about **0.800** of the fusion power (**67.79 MW**) leaves as **14.1 MeV** DT neutrons, which load
  the first wall and structure (BR-OUT-3).
- **A small, well-characterised set of channels.** The fast field drives threshold reactions, (n,p), (n,alpha) and (n,2n);
  the moderated field drives (n,gamma) capture. Public dosimetry cross sections: 54Fe(n,p)54Mn about **0.30 b** and
  56Fe(n,p)56Mn **0.112 b** at 14.1 MeV, 93Nb(n,2n) about **0.46 b**, and thermal captures such as 59Co(n,gamma)60Co at
  **37.2 b** (ENDF/B-VIII.0, IRDFF-II).
- **The short-term dose is a relay.** As a component cools the dominant emitter hands off: 56Mn (2.58 h) and W-187 (23.7 h)
  in the first day, 51Cr (27.7 d) over weeks, 54Mn (**312 d**, **834.8 keV**) from about a month to a few years, then 60Co
  (**5.27 yr**, 1173 and 1332 keV) (NNDC, DDEP).
- **A few tramp elements set the long tail.** The nuclides that persist for centuries to millennia are bred almost entirely
  from trace cobalt, niobium, nickel and molybdenum: 60Co (5.27 yr), 94Nb (**2.0e4 yr**, 703 and 871 keV), 63Ni (100 yr) and
  59Ni (7.6e4 yr). The matrix elements largely decay away.
- **The material classes rank cleanly.** By the illustrative time to a hands-on recycling or clearance level, silicon carbide
  and vanadium alloys are lowest, reduced-activation steel reaches recycling in about a century, tungsten is higher,
  copper alloys higher still, and conventional austenitic steel stays above the threshold for millennia.

## The honest limit
Reduced-activation design is a composition payoff, not a shielding one: it removes cobalt, niobium, nickel and molybdenum so the
long-lived nuclides they would breed are never made. The **material-class ranking and the times to clearance are illustrative**,
drawn from the public literature; the **absolute activation inventory of any specific component** is outside this record and is
the province of the neutronics and activation twin (KFE-043) and the component-level waste study (KFE-036).

## Contents of this package
```
KFE-118_README.md             this file
KFE-118_CITATION.cff          machine-readable citation
KFE-118_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-118_RELATED.md            human-readable interlink index
KFE-118_PROVENANCE.md         sources, grounding, validation standard
KFE-118_REPRODUCE.md          environment + step-by-step re-run
KFE-118_DATA_DICTIONARY.md    field definitions for every data file
KFE-118_NOTICE.md             copyright + rights + no-competing-interests
KFE-118_LICENSE               Apache-2.0 (code / scripts)
KFE-118_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-118_CONTACT.md            public contact -> /contact
KFE-118_MANIFEST.txt          file list (generated)
KFE-118_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-118_public_anchors.json
data/     KFE-118_canonical_anchors.csv - KFE-118_nuclides.csv - KFE-118_channels.csv - KFE-118_materials.csv - KFE-118_gates.csv/.json
figures/  KFE-118_fig2_relay.{png,svg} - KFE-118_fig3_materials.{png,svg} - KFE-118_fig1_channels.{png,svg} - KFE-118_figures_index.csv
scripts/  KFE-118_make_figures.py - KFE-118_verify_canon.py - KFE-118_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-118_make_figures.py        # regenerate all three figures from data/
python3 KFE-118_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, no internal material
compositions or impurity levels, and no legal or review meta. The Kronos performance values are frozen public-canon anchors,
each carrying its serial; the breeder serials resolve in the Physics De-Risking Register (KFE-001). All activation and decay
data are established public values cited to ENDF/B-VIII.0, the FENDL and IRDFF-II libraries, and the NNDC and DDEP decay
evaluations. The breeder (Hyperion) is the machine whose neutron economy loads these materials, with a fuel mission and no
net-electricity claim. No component activation inventory for any Kronos machine is computed or claimed, and absolute activity,
decay heat, waste mass, economics and siting are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

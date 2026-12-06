# KFE-125: A Radioisotope Supply-Chain and Production-Capacity Assessment for a Fusion-Neutron Source

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.118.
DOI **10.5281/zenodo.24613608**.
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
An **original**, qualitative, public-baseline assessment of where a compact fusion-neutron source could sit in the global
radioisotope supply picture. Technetium-99m is the workhorse of diagnostic imaging; it is eluted in the hospital from a
generator holding its parent molybdenum-99, which today is made almost entirely by uranium fission in a small and ageing set
of research reactors, and which cannot be held in stock because it decays within days. This record locates a fusion-neutron
source on the neutron-energy axis, identifies the class of threshold reactions its fast spectrum suits, compares it in
character with the fission and accelerator modalities, and reads its place in the supply picture as a fission-free,
spectrum-distinct complement that broadens the production base.

This is a **public-baseline** record, and it is deliberately **qualitative on capacity**. Every quantitative value is Kronos
public canon, established public nuclear data cited to its library, or public supply context from the open OECD/NEA and
National Academies reviews. **No internal supply-chain, production-capacity, cost, price, or market figure appears anywhere,
and no supplier is named.**

## The headline points
- **The incumbent supply is concentrated and ageing.** Almost all molybdenum-99 is made by uranium fission (235U mass-99
  chain yield **6.1%**) in a small number of research reactors, several commissioned in the 1960s. Because molybdenum-99
  decays with a **65.94 h** half-life it cannot be held in stock; the chain is just-in-time, and simultaneous reactor
  outages produced worldwide shortages in 2009 and 2010 (OECD/NEA, NAS 2016).
- **A fusion source occupies a different place on the energy axis.** A thermal reactor operates near 0.025 eV; a DT fusion
  source delivers **14.1 MeV** neutrons. The production reaction **100Mo(n,2n)99Mo** has a threshold near 9 MeV and a broad
  peak of about **1.5 b** at 14 to 15 MeV, a region a reactor has no neutrons at (ENDF/B-VIII.0, IRDFF-II).
- **It is fission-free and proliferation-free.** The route uses no highly or low enriched uranium and makes no
  fission-product stream, so it carries none of the HEU-minimisation or fission-waste burden that has shaped public policy.
- **The fast spectrum suits a definable class of reactions.** A 14 MeV source is well matched to the threshold reactions
  (n,2n), (n,p) and (n,alpha), and poorly matched to thermal capture (n,gamma), which is the reactor's domain; it makes no
  fissile target. 100Mo(n,2n)99Mo is the cleanest public exemplar of the suited class.
- **It broadens the production base.** Supply security comes from diversity of modality and geography; a fission-free,
  spectrum-distinct modality adds a path that does not share the failure modes of the fission fleet, which is the resilience
  argument the open supply reviews have long made for a mixed base.

## The honest limits
Many fast-neutron products, the fusion (n,2n) included, are **carrier-added**: the product is created inside the target and
cannot be chemically separated, so its specific activity is lower than the no-carrier-added product that fission yields,
and it needs gel-type or concentration generators rather than the classic alumina column (NAS 2016, IAEA NF-T-5.4). A fusion
source is therefore a complement to, not a drop-in replacement for, the no-carrier-added fission supply of the
highest-demand isotopes. Absolute production capacity, economics and siting are programme-level matters, reported separately
and deliberately absent here.

## Contents of this package
```
KFE-125_README.md             this file
KFE-125_CITATION.cff          machine-readable citation
KFE-125_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-125_RELATED.md            human-readable interlink index
KFE-125_PROVENANCE.md         sources, grounding, validation standard
KFE-125_REPRODUCE.md          environment + step-by-step re-run
KFE-125_DATA_DICTIONARY.md    field definitions for every data file
KFE-125_NOTICE.md             copyright + rights + no-competing-interests
KFE-125_LICENSE               Apache-2.0 (code / scripts)
KFE-125_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-125_CONTACT.md            public contact -> /contact
KFE-125_MANIFEST.txt          file list (generated)
KFE-125_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-125_public_anchors.json
data/     KFE-125_canonical_anchors.csv · KFE-125_energy_map.csv · KFE-125_modalities.csv · KFE-125_suitability.csv · KFE-125_gates.csv/.json
figures/  KFE-125_fig1_energymap.{png,svg} · KFE-125_fig2_modalities.{png,svg} · KFE-125_fig3_suitability.{png,svg} · KFE-125_figures_index.csv
scripts/  KFE-125_make_figures.py · KFE-125_verify_canon.py · KFE-125_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-125_make_figures.py        # regenerate all three figures from data/
python3 KFE-125_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only, and qualitative on capacity by construction. This package contains no financial, supply-chain, or
intellectual-property content, no production-capacity figure, and no legal or review meta. The Kronos performance values are
frozen public-canon anchors, each carrying its serial; the breeder serials resolve in the Physics De-Risking Register
(KFE-001). The nuclear data are established public values cited to ENDF/B-VIII.0, the IRDFF-II dosimetry library, the IAEA
evaluations, and the NNDC and DDEP decay data, and the supply context is drawn from the open OECD/NEA and National Academies
reviews. The breeder (Hyperion) is the machine whose neutron economy co-produces this isotope stream, with a fuel mission and
no net-electricity claim. Absolute production capacity, economics and siting are reported separately and are not part of this
deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

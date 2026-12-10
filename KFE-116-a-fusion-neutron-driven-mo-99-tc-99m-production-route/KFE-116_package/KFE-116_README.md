# KFE-116: A Fusion-Neutron-Driven Mo-99 / Tc-99m Production Route from the Hyperion Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.109.
DOI **10.5281/zenodo.24613586**.
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
An **original** record that sets out, on established public nuclear data, a fission-free route to molybdenum-99 and
technetium-99m driven by the **Hyperion** breeder as a 14.1 MeV neutron source. Technetium-99m is the workhorse of
diagnostic nuclear medicine; it is eluted in the hospital from a generator holding its parent molybdenum-99, which today is
made almost entirely by uranium fission in a small and ageing set of research reactors. This record lays out the relevant
public reaction channels, a conceptual target and irradiation picture, the technetium-99m generator downstream, and the
honest limitation that the fast-neutron product is carrier-added.

This is a **public-baseline** record. Every quantitative value is either established public nuclear data cited to its
library, or a clearly-labelled order-of-magnitude estimate from public data. **No Kronos-specific production rate is
measured or claimed anywhere.**

## The headline points
- **A bright 14 MeV neutron source.** At the public canon design point Hyperion runs fusion power **85.04 MW** at gain
  **3.076** and plasma current **9.66 MA**; about **0.800** of the fusion power (**67.79 MW**) leaves as **14.1 MeV** DT
  neutrons. Dividing 85.04 MW by 17.59 MeV per DT reaction gives of order **3e19** neutrons per second, an order-of-magnitude
  figure that follows directly from public canon and is not a measured yield (BR-OUT-3).
- **The fast reaction peaks on the DT line.** The production reaction **100Mo(n,2n)99Mo** has a threshold near **8.4 MeV** and
  a broad cross-section peak of about **1.5 b** at 14 to 15 MeV (ENDF/B-VIII.0, IRDFF-II); the DT neutron at 14.1 MeV sits on
  the peak, a region thermal reactors cannot reach.
- **It dominates the direct channels.** On peak production cross section the fusion (n,2n) route at about **1500 mb** is well
  above the cyclotron (p,2n) (**280 mb**), the linac (gamma,n) (**150 mb**) and the reactor (n,gamma) (**130 mb**, 0.13 b)
  routes. Fission is the incumbent by a different, yield-based mechanism (235U mass-99 chain yield **6.1%**).
- **The generator downstream is the ordinary one.** Molybdenum-99 (**65.94 h**) beta-decays about **87.5%** through
  technetium-99m (**6.01 h**), whose **140.5 keV** gamma at about 89% is the imaging line, then to long-lived Tc-99 and
  stable Ru-99 (NNDC, DDEP).
- **A conceptual saturation yield.** From A_sat = N sigma phi, a 100 g enriched 100Mo target (about 6e23 atoms) at an
  illustrative fast flux of order **1e14** with sigma about 1.5 b gives a saturation activity of order **1e3 Ci** (about
  2400 Ci), scaling linearly with flux and enrichment; a one-week irradiation reaches about **0.83** of saturation. A
  clearly-labelled conceptual estimate, not a measured yield and not a plant capacity.

## The honest limit
The fast route makes **carrier-added** molybdenum-99: the 99Mo is born inside the 100Mo target and is chemically
inseparable from it, so its specific activity is low, unlike the no-carrier-added molybdenum-99 that fission yields after
separation from uranium. Low-specific-activity molybdenum-99 needs gel-type or concentration generators rather than the
classic alumina column (NAS 2016, IAEA NF-T-5.4), so the fusion route is best read as a complement to, not a drop-in
replacement for, the incumbent supply. Target heat removal and enriched-100Mo recovery are conceptual engineering items.

## Contents of this package
```
KFE-116_README.md             this file
KFE-116_CITATION.cff          machine-readable citation
KFE-116_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-116_RELATED.md            human-readable interlink index
KFE-116_PROVENANCE.md         sources, grounding, validation standard
KFE-116_REPRODUCE.md          environment + step-by-step re-run
KFE-116_DATA_DICTIONARY.md    field definitions for every data file
KFE-116_NOTICE.md             copyright + rights + no-competing-interests
KFE-116_LICENSE               Apache-2.0 (code / scripts)
KFE-116_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-116_CONTACT.md            public contact -> /contact
KFE-116_MANIFEST.txt          file list (generated)
KFE-116_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-116_public_anchors.json
data/     KFE-116_canonical_anchors.csv · KFE-116_xsec.csv · KFE-116_routes.csv · KFE-116_decay.csv · KFE-116_yield.csv · KFE-116_gates.csv/.json
figures/  KFE-116_fig1_xsec.{png,svg} · KFE-116_fig2_routes.{png,svg} · KFE-116_fig3_yield.{png,svg} · KFE-116_figures_index.csv
scripts/  KFE-116_make_figures.py · KFE-116_verify_canon.py · KFE-116_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-116_make_figures.py        # regenerate all three figures from data/
python3 KFE-116_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or
review meta. The Kronos performance values are frozen public-canon anchors, each carrying its serial; the breeder serials
resolve in the Physics De-Risking Register (KFE-001). All nuclear data are established public values cited to ENDF/B-VIII.0,
the IRDFF-II dosimetry library, the IAEA evaluations, and the NNDC and DDEP decay data. The breeder (Hyperion) is the
machine whose neutron economy co-produces this isotope stream, with a fuel mission and no net-electricity claim. No
molybdenum-99 production rate for any Kronos machine is measured or claimed, and absolute plant capacity, economics and
siting are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

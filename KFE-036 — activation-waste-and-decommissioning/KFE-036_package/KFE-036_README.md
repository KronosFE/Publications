# KFE-036: Component Activation, Waste-Class Routing, and Decommissioning of a Low-Activation Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.29.
DOI **10.5281/zenodo.24546836** (supersedes 10.5281/zenodo.22645846).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The end-of-life activation and waste account for **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder. A fusion breeder's environmental case is settled at end of life, in the activation it accumulates, the waste
classes that inventory passes through as it cools, and the ease with which the machine is retired. This record makes a
transport-driven, per-component activation calculation on the frozen 85.04 MW design point, routes each component
through the United States 10 CFR 61.55 waste classes as it cools, and closes the passive-safety, stored-energy,
decommissioning-footprint and fuel-balance envelope. The central finding is that the clean end of life is a computed
consequence of a deliberately clean material choice, not a mitigation bolted on afterward: the qualified structure carries no long-lived activity above clearance-relevant levels (f_LL = 0).

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **No greater-than-Class-C waste, gate BR-L1-A10.** Every activated component classifies at or below Class C at all
  cooling times; the largest Class-C sum-of-fractions index anywhere is the ceramic breeder at **9.4 x 10^-3**, two
  orders of magnitude below the regulatory boundary. The Class-C index is driven everywhere by **14C** and stays
  <= 2.6 x 10^-3 in both zones; only recoverable tritium pushes any stream above Class A.
- **Long-lived isotopic fraction zero, gate ENV-A2.** The qualified low-activation high-entropy-alloy structure routes
  intermediate-level (ILW) at one year, low-level (LLW) at ten, and **clearable** at one hundred, with a long-lived
  (half-life > 100 yr) activity fraction of **0.0 at every cooling time**, because the composition screen excludes the
  94Nb, 93Zr and molybdenum channels that trap conventional alloys indefinitely. The one-year inventory is carried by
  181W, 182Ta, 185W and 46Sc (half-lives of months).
- **Transport flux, gate BR-L2-A23.** First-wall total flux **5.628 x 10^14** n/cm2/s at a **1.89 MW/m2** wall load,
  17.1% of it in the 14 MeV band, normalized to the fusion source **S_n = 3.02 x 10^19** n/s; breeder-zone flux
  1.302 x 10^14 n/cm2/s. Tallied on a 175-group VITAMIN-J structure in a three-dimensional OpenMC/DAGMC model.
- **Passive safety, gate ENV-A3.** One-year decay heat **<= 62 W/kg** (shutdown density ~0.43 MW/m3, two orders below
  fission post-shutdown), no melt pathway. Stored energies are small: **16.06 MJ** plasma thermal (~3.8 kg TNT) and a
  radiologically inert ~0.3 GJ coil field (25.5 and 112.9 MJ/m3 at 8 and 16.84 T).
- **Decommissioning footprint, gate ENV-A1.** Of order **40 t** steel and **90 m3** concrete per megawatt of fusion power (3 to 4 kt steel per unit); because the structure clears within a century the majority is recyclable.
- **Fuel and resource footprint, gate ENV-A4.** Net tritium exported **3.79 kg/yr** (reproducing the toolkit 3.836 to
  within 1.2%); a six-unit fleet draws ~1.35 t/yr of natural lithium, about 5 x 10^-8 of reserves per year.
- **Design point, gate BR-L1-A10.** P_fus 85.04 MW, Q 3.076, I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m,
  aspect ratio 2.5, delta -0.30, kappa 2.0.

## The honest finding
The tungsten and tantalum activation cross-sections were absent from the reduced library used for the first-wall
component, so the tungsten armour was excluded and the EUROFER re-normalized to its exact retained number densities;
the first-wall 0-to-10-year activity and decay-heat figures are therefore conservative lower bounds that can only rise
modestly when the W/Ta channels are restored. This does not affect the central conclusion: the Class-C index margin is
two orders of magnitude, the long-lived fraction is set by the absence of Nb/Mo/Zr rather than by W/Ta, and completing
the W/Ta activation on the same ALARA chain is the confirming calculation for the bulk-structure result free of
greater-than-Class-C waste.

## Contents of this package
```
KFE-036_README.md             this file
KFE-036_CITATION.cff          machine-readable citation
KFE-036_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-036_RELATED.md            human-readable interlink index
KFE-036_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-036_REPRODUCE.md          environment + step-by-step re-run
KFE-036_DATA_DICTIONARY.md    field definitions for every data file
KFE-036_NOTICE.md             copyright + rights + no-competing-interests
KFE-036_LICENSE               Apache-2.0 (code / scripts)
KFE-036_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-036_CONTACT.md            public contact -> /contact
KFE-036_MANIFEST.txt          file list (generated)
KFE-036_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-036_public_anchors.json
data/     KFE-036_canonical_anchors.csv · KFE-036_activity.csv · KFE-036_waste_index.csv · KFE-036_clearance.csv · KFE-036_gates.csv/.json
figures/  KFE-036_fig1_activity.{png,svg} · KFE-036_fig2_waste_index.{png,svg} · KFE-036_fig3_clearance.{png,svg} · KFE-036_figures_index.csv
scripts/  KFE-036_make_figures.py · KFE-036_verify_canon.py · KFE-036_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-036_make_figures.py        # regenerate all three figures from data/
python3 KFE-036_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate serial; the
serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and economics
is reported separately and is not part of this deposit. The Monte Carlo transport and the parametric cooling sweeps ran
on a GPU high-performance-computing campaign; the inventory solve and the analytic cross-checks were evaluated on an
in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**

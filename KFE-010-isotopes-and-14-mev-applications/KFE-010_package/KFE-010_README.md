# KFE-010: The Medical-Isotope Mission of a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.3.
DOI **10.5281/zenodo.24546756** (supersedes 10.5281/zenodo.22645762).
Authors: P. I. Ford, R. J. Weggel, C. F. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The public record of the **isotope-production and materials-qualification missions** of Hyperion, the
compact negative-triangularity spherical-tokamak breeder. A tritium breeder is, before it is anything else, a
bright and steady source of 14 MeV neutrons, and that source makes things the world is short of: a
fission-free molybdenum-99 diagnostic route, scoped targeted-alpha emitters, a family of byproduct isotopes,
and a true fusion-spectrum volume for qualifying structural materials. Every output is booked as capability,
not revenue.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly
to the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- Frozen source: gain **Q = 3.076** at **85.04 MW**, neutron power **67.79 MW**, source strength
  **3.01x10^19 n s^-1**, first-wall fast flux **7.0x10^14 n cm^-2 s^-1**, wall load **1.885 MW m^-2**,
  first-wall damage **18.9 dpa fpy^-1** (gates BR-L1-A5, BR-L1-A9, BR-L1-A13).
- Molybdenum-99 (n,2n) route on a first-wall natural-Mo target: **1,981 Ci per 100 g** after a 14-day
  irradiation (97.1% of the **2,041 Ci** saturation), with a closed-form cross-check at 1.74 kCi versus the
  frozen Monte-Carlo **2.04 kCi** (about 15% agreement, effective folded cross-section 1.76 b).
- Technetium-99m generator: two-step Bateman chain, branching **b = 0.876**, half-lives **65.94 h** and
  **6.007 h**, transient-equilibrium peak **t* ~ 23 h** (roughly daily elution).
- Materials qualification: full-rate fast-neutron capability **~59x** a reference facility; a
  **21.6 L** volume above 10 dpa fpy^-1, **315x** the IFMIF and **630x** the single-beam IFMIF-DONES
  equivalent, in a true 14 MeV spectrum.
- The honest boundary: source strength and wall load are collinear, so a **1.79x** source point
  (5.39x10^19 n s^-1) costs 1.79x the centrepost damage and leaves the duty band; the consumable centrepost,
  not the plasma, caps the co-production.
- Strategic ledger: tritium burn **4.77 kg-T fpy^-1**, net tritium 0.9 to 3.8 kg fpy^-1 across the blanket
  lever, helium-3 co-product **~0.9 kg yr^-1** per unit.
- Candour, stated once: the molybdenum-99 yield is a frozen, computed anchor reproduced two ways; the
  alpha-emitter and byproduct yields are **capability projections**, not operating yields.

## Contents of this package
```
KFE-010_README.md             this file
KFE-010_CITATION.cff          machine-readable citation (3 authors)
KFE-010_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-010_RELATED.md            human-readable interlink index
KFE-010_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-010_REPRODUCE.md          environment + step-by-step re-run
KFE-010_DATA_DICTIONARY.md    field definitions for every data file
KFE-010_NOTICE.md             copyright + rights + no-competing-interests
KFE-010_LICENSE               Apache-2.0 (code / scripts)
KFE-010_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-010_CONTACT.md            public contact -> /contact
KFE-010_MANIFEST.txt          file list (generated)
KFE-010_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-010_public_anchors.json
data/     KFE-010_canonical_anchors.csv - KFE-010_mo99_buildup.csv - KFE-010_flux_scaling.csv -
          KFE-010_materials_capability.csv - KFE-010_source_trade.csv - KFE-010_gates.csv/.json
figures/  KFE-010_fig1_mo99_buildup.{png,svg} - KFE-010_fig2_flux_scaling.{png,svg} -
          KFE-010_fig3_materials_capability.{png,svg} - KFE-010_fig4_source_trade.{png,svg} -
          KFE-010_figures_index.csv
scripts/  KFE-010_make_figures.py - KFE-010_verify_canon.py - KFE-010_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-010_make_figures.py        # regenerate all four figures from data/
python3 KFE-010_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and
no legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its
gate serial; the serials resolve in the Physics De-Risking Register (KFE-001). The isotope and test yields are
booked as capability, never as revenue, and economics is reported separately and is not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**

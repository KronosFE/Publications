# KFE-048: Collisional-Radiative Impurity-Radiation Modeling for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.41.
DOI **10.5281/zenodo.24546857** (supersedes 10.5281/zenodo.22645883).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The radiated-power budget for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder,
solved as a collisional-radiative problem. A tungsten first wall is the right plasma-facing material and, at
nuclear charge 74, the worst possible core contaminant, so the radiated-power ledger has to be quantified, not
assumed. This record computes the coronal cooling curves for tungsten and argon from the public OpenADAS atomic
data, confirms the hydrogenic radiation budget by an independent route, and profile-integrates the result into a
single engineering number: a tungsten tolerance that sets a core-purity target the divertor and
impurity-screening systems must deliver.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly
to the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The machine (design point).** Gain Q = **3.076** at fusion power **85.04 MW**, plasma current **9.66 MA**,
  on-axis field 8.0 T (centrepost peak 16.84 T), major radius 1.20 m, aspect ratio 2.5, elongation 2.0, negative
  triangularity -0.30. Core electron temperature 15 keV, density 4.0e20 per cubic metre at Greenwald fraction
  0.30, plasma volume **10.9 cubic metres** (config-22021).
- **The cooling curves, gate BR-L2-A29.** Under a coronal charge-state balance from OpenADAS ADF11 coefficients,
  tungsten radiates at L_z = **5.70e-32 W m3** in the 15 keV core with a mean charge **61.9** (about 84 percent
  stripped), peaking at **2.05e-31** near 1 keV. Argon is two orders of magnitude weaker in the core
  (**1.45e-33**) but about **13 times harder** at the 100 eV edge (1.94e-32), the signature of a benign edge
  radiator. The 15 keV core is evaluated by direct table lookup on a 1 eV to 50 keV grid, with no extrapolation.
- **The hydrogenic radiation budget, gate KX-L1-A3.** P_rad = **4.670 MW**, split into bremsstrahlung
  **3.117 MW** and synchrotron **1.553 MW** at an effective charge **Z_eff = 1.158** carried entirely by the
  D/T/He fuel-ash mix. The budget excludes impurity line radiation by construction, which the coronal model
  supplies.
- **The independent cross-check, gate KX-L1-A3 / BR-L2-A29.** An ADAS hydrogenic route gives **2.40 MW**, which
  scaled by Z_eff recovers about **2.8 MW** against the register bremsstrahlung 3.117 MW, agreeing to within
  **10 to 20 percent** by a route that shares none of the transport model's assumptions.
- **The core-purity budget, gate BR-L2-A29.** Profile-integrating the cooling curves gives a tungsten tolerance
  of **0.19 MW per ppm**. Holding core tungsten at or below **3 ppm** keeps the impurity add-on under 0.6 MW
  (below 13 percent of the budget); an uncontrolled **42 ppm** would reach about **7.9 MW**, roughly 2.7 times
  the hydrogenic radiation.
- **The effective-charge partition, gate BR-L2-A29.** Carrying the same excursion delta Z_eff = **0.158**, argon
  needs about twelve times more atoms than tungsten yet tungsten still radiates over four times harder. The light
  seed is a benign, edge-weighted **+39 percent** (about 1.8 MW); the heavy contaminant is a core-weighted
  2.7 times overload.

## The honest finding
The cooling curves are computed at coronal equilibrium, the zero-density limit of the collisional-radiative
system. A transport-resolved, charge-state-non-equilibrium edge model coupled to a scrape-off-layer solver is
the single named next step. It would refine the edge argon behaviour and the seeding efficiency, but it does not
change the core-purity budget, which is set by the core value of the tungsten cooling factor and is robust to
the coronal assumption (grid-halving shifts the core value by less than 0.5 percent). The core budget is firm;
the edge argon correction is owed.

## Contents of this package
```
KFE-048_README.md             this file
KFE-048_CITATION.cff          machine-readable citation
KFE-048_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-048_RELATED.md            human-readable interlink index
KFE-048_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-048_REPRODUCE.md          environment + step-by-step re-run
KFE-048_DATA_DICTIONARY.md    field definitions for every data file
KFE-048_NOTICE.md             copyright + rights + no-competing-interests
KFE-048_LICENSE               Apache-2.0 (code / scripts)
KFE-048_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-048_CONTACT.md            public contact -> /contact
KFE-048_MANIFEST.txt          file list (generated)
KFE-048_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-048_public_anchors.json
data/     KFE-048_canonical_anchors.csv - KFE-048_cooling_curves.csv - KFE-048_budget.csv - KFE-048_headroom.csv - KFE-048_cross_check.csv - KFE-048_gates.csv/.json
figures/  KFE-048_fig1_cooling_curves.{png,svg} - KFE-048_fig2_budget.{png,svg} - KFE-048_fig3_headroom.{png,svg} - KFE-048_figures_index.csv
scripts/  KFE-048_make_figures.py - KFE-048_verify_canon.py - KFE-048_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-048_make_figures.py        # regenerate the three figures from data/
python3 KFE-048_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and
no legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its
gate serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no
net-electricity claim, and economics is reported separately and is not part of this deposit. The underlying
atomic data are publicly available from OpenADAS. The collisional-radiative grid sweep ran on a GPU
high-performance-computing campaign; the reduced-order profile integrals ran on commodity CPU.

Contact: **https://www.kronosfusionenergy.com/contact**

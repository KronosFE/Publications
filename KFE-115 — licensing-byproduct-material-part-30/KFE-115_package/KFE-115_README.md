# KFE-115, The Sub-100 MW Byproduct-Material Thesis: Why a Compact Spherical-Tokamak Breeder Licenses Under NRC 10 CFR Part 30 Rather Than Part 50
**Kronos Fusion Energy, a family-owned American company. Dec 2026 Edition (v2).**

Data and code package for the paper above.

- **Paper DOI:** 10.5281/zenodo.24546967  (supersedes 10.5281/zenodo.22645756)
- **Authors:** P. I. Ford (ORCID 0000-0003-0395-1752); G. L. Kulcinski (ORCID 0000-0001-5635-4906)
- **Canonical number:** 2.108
- **Product line:** BREEDER (Hyperion)
- **Mirrors:** GitHub https://github.com/KronosFE/kronos-ml

## What this establishes
A sub-100 MW compact spherical-tokamak breeder licenses under NRC 10 CFR Part 30 as
byproduct material, not under Part 50/52 as a production or utilization facility. The
case is quantitative: the statutory predicate (no special nuclear material, no
self-sustaining fission chain reaction) places the facility in the materials framework,
and a first-principles maximum-accident dose chain puts the 1 rem contour at 239 m for a
design-basis gram-scale tritium release. The activated structure classifies at or below
10 CFR 61.55 Class C with no greater-than-Class-C waste, and there is no decay-heat melt
drive (0.95 MW at 1 s, walk-away temperature at or below 710 C).

## What's here
| Folder | Contents |
|--------|----------|
| `inputs/` | frozen public-canon anchor deck (`KFE-115_public_anchors.json`) |
| `data/`   | dose-distance and contour sweeps, chi/Q, source-term and neutron-load ladders, waste sum-of-fractions, decay-heat trajectory, canonical anchors, register serials (CSV/JSON) |
| `figures/`| the five package figures (PNG + SVG) and their index |
| `scripts/`| figure generator, public-canon checker, reproduce notebook |

## Reproduce
See `KFE-115_REPRODUCE.md`. The dose and dispersion model is closed form and the figures
regenerate from the CSVs in `data/` with only matplotlib.

## Provenance and validation
See `KFE-115_PROVENANCE.md`. Every design quantity is a frozen anchor in the Kronos
Physics De-Risking Register (KFE-001), carried here exactly; v2 changes presentation and
packaging, not values.

## Related Kronos work
See `KFE-115_RELATED.md`.

## License
Code: Apache-2.0 (`KFE-115_LICENSE`). Data, figures, text: CC-BY-4.0 (`KFE-115_LICENSE-DATA`).

## Competing interests
The authors declare no competing financial interests.

## Contact
Public enquiries: https://www.kronosfusionenergy.com/contact

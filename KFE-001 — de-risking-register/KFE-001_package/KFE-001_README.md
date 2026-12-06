# KFE-001, The Physics De-Risking Register
**Kronos Fusion Energy, a family-owned American company · Dec 2026 Edition (v2)**

*The Physics De-Risking Register: Gate-by-Gate Evidence, Independently Re-Run and Stamped, Across a
Compact Spherical-Tokamak Breeder and Its D–³He Tandem-Mirror Burners*

Data and code package for the record above. This is the public, gate-by-gate evidence layer for the
Kronos compact spherical-tokamak breeder (Hyperion) and its D–³He tandem-mirror burners (Aegis,
MetroVolt): every headline anchor carries a gate serial and is independently re-run and stamped.

- **Paper DOI:** 10.5281/zenodo.24546453  (supersedes 10.5281/zenodo.22645689)
- **Author:** P. I. Ford, ORCID 0000-0003-0395-1752
- **Affiliation:** Kronos Fusion Energy
- **Product line:** Breeder (Hyperion) + Burner (Aegis / MetroVolt), a line-wide evidence register
- **Mirrors:** Harvard Dataverse 10.7910/DVN/QCVFEQ · GitHub https://github.com/KronosFE/kronos-ml
- **License:** code Apache-2.0 · data / figures / text CC-BY-4.0

## What's here
| Path | Contents |
|------|----------|
| `../the-physics-de-risking-register-gate-by-gate-evidence.html` | the branded, interactive paper |
| `../the-physics-de-risking-register-gate-by-gate-evidence.pdf` | print-clean PDF export |
| `inputs/KFE-001_public_anchors.json` | the frozen public-canon anchor deck the register verifies against |
| `data/KFE-001_gates.csv` / `.json` | the public gate roster (serial · machine · layer · domain · title · code · verdict) |
| `data/KFE-001_canonical_anchors.csv` | the public canonical parameters, each with its gate serial |
| `data/KFE-001_confinement_quartet.csv` | the four negative-triangularity gates behind Figure 1 |
| `figures/` | Figure 1 (confinement quartet) and Figure 2 (roster census), PNG + SVG, + index |
| `scripts/KFE-001_make_figures.py` | regenerates both figures from data/ |
| `scripts/KFE-001_verify_canon.py` | confirms the paper holds public canon |
| `scripts/KFE-001_reproduce.ipynb` | one-notebook figure regeneration + canon check |

The paper HTML and PDF are named by the full title (no KFE prefix, for SEO); the folder, the package
files, the manifest and the share image keep their `KFE-001` names.

## Quick start
```bash
cd scripts
python3 KFE-001_make_figures.py     # -> figures/*.png, *.svg
python3 KFE-001_verify_canon.py     # -> public canon check
```

## Reproduce
See `KFE-001_REPRODUCE.md`. **Provenance & validation:** `KFE-001_PROVENANCE.md`.
**Related Kronos work:** `KFE-001_RELATED.md`. **Field definitions:** `KFE-001_DATA_DICTIONARY.md`.

## Public-record scope
Public baseline only. No financials, no supply-chain, no CAD, no IP/patent specifics, no roadmap beyond
the public canon timeline. The gate roster is the public physics-and-engineering evidence set; internal
working annotations and internal-boundary gates are held back. Every number is a frozen public-canon
anchor, nothing is re-derived and no value is changed from v1.

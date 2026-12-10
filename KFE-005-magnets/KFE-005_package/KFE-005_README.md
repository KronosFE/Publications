# KFE-005, The REBCO High-Field Superconductor Basis
**Kronos Fusion Energy, a family-owned American company · Dec 2026 Edition (v2)**

*The REBCO High-Field Superconductor Basis: Conductor, Winding, and the Field Envelope for the Breeder
Centrepost and Burner Plug*

Data and code package for the record above. The paper sets down the governing mechanics of a high-field
REBCO winding as explicit equations, adds a graded per-turn pre-load that flattens the Lorentz strain, and
shows that both Kronos magnets, the breeder centrepost at 16.84 T and the burner plug at 26.49 T, qualify
under one bore-resolved mechanics. The binding limit of a high-field REBCO magnet is the irreversible winding
strain, not the conductor current.

- **Paper DOI (v2):** 10.5281/zenodo.24546746  (supersedes 10.5281/zenodo.22645697)
- **Authors:** P. I. Ford (ORCID 0000-0003-0395-1752); R. J. Weggel (ORCID 0009-0006-6896-3323); C. F. Weggel (ORCID 0009-0009-1490-8785)
- **Affiliation:** Kronos Fusion Energy, a family-owned American company
- **Product line:** Cross-cutting, the magnet basis shared by the breeder (Hyperion) centrepost and the burner (Aegis / MetroVolt) plug
- **Mirrors:** Harvard Dataverse 10.7910/DVN/QCVFEQ · GitHub https://github.com/KronosFE/kronos-ml
- **License:** code Apache-2.0 · data / figures / text CC-BY-4.0

## What's here
| Path | Contents |
|------|----------|
| `the-rebco-high-field-superconductor-basis-conductor-winding-field-envelope.html` *(folder root)* | the branded, interactive paper |
| `the-rebco-high-field-superconductor-basis-conductor-winding-field-envelope.pdf` *(folder root)* | print-clean PDF export |
| `inputs/KFE-005_public_anchors.json` | the frozen public-canon anchor deck the record verifies against |
| `data/KFE-005_canonical_anchors.csv` | the public canonical parameters, each with its gate serial |
| `data/KFE-005_verification.csv` | the gate validators this paper cites (serial, machine, domain, verdict, card URL) |
| `data/KFE-005_field_envelope.csv` | the field envelope behind Figure 1 |
| `data/KFE-005_pmag_reinforcement.csv` | the magnetic-pressure and reinforcement anchors behind Figure 2 |
| `data/KFE-005_strain_envelope.csv` | the frozen strain anchors behind Figure 3 |
| `data/KFE-005_loadline.csv` | the two-magnet temperature-margin load line behind Figure 4 |
| `figures/` | Figures 1 to 4, PNG + SVG, + index |
| `scripts/KFE-005_make_figures.py` | regenerates all four figures from `data/` |
| `scripts/KFE-005_verify_canon.py` | fails on any drift from public canon or any forbidden value |
| `scripts/KFE-005_reproduce.ipynb` | one-notebook figure regeneration + canon check |

## Quick start
```bash
cd scripts
python3 KFE-005_make_figures.py     # -> figures/*.png, *.svg
python3 KFE-005_verify_canon.py     # -> canon check
```

## Reproduce
See `KFE-005_REPRODUCE.md`. **Provenance & validation:** `KFE-005_PROVENANCE.md`.
**Related Kronos work:** `KFE-005_RELATED.md`. **Field definitions:** `KFE-005_DATA_DICTIONARY.md`.

## Public-record scope
Public baseline only. No financials, no supply-chain, no CAD, no IP/patent specifics, no roadmap beyond the
public canon timeline, no compute-environment detail. Every performance number is a design target, a model
output, or an inference from public REBCO literature; nothing has been fabricated or measured, and no value is
changed from v1. The gate set shipped here is the public physics-and-engineering evidence; internal build and
supply-chain gates are held back by design.

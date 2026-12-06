# KFE-024, REBCO Conductor and Stabilizer Materials Under Neutron Irradiation
**Kronos Fusion Energy, a family-owned American company · Dec 2026 Edition (v2)**

*REBCO Conductor and Stabilizer Materials Under Neutron Irradiation: The Un-Doped-Tape Rule, Graphene-Reinforced
Stabilizers and V2O3 Self-Protection for a Spherical-Tokamak Breeder*

Data and code package for the record above. In a fusion neutron environment the REBCO conductor specification
changes. A two-population pinning model with a displacement-damage sink predicts that the plain un-doped tape
outlasts the artificial-pinning-centre tape on break-even fluence (5.64 vs 3.82e22 n/m2, a factor of 1.48;
ordering robust at probability 1.00 over 4,000 samples), the damage localises on the oxygen sublattice (about
78 percent), a graphene-reinforced ultra-pure aluminium stabiliser beats copper to 35 T, and a V2O3 Mott
interlayer gives passive turn-to-turn self-protection. The quench budget closes with a 3.67 s adiabatic margin
and a 63 K peak under active detection.

- **Paper DOI (v2):** 10.5281/zenodo.24546814  (supersedes 10.5281/zenodo.22645779)
- **Authors:** P. I. Ford (ORCID 0000-0003-0395-1752); G. L. Kulcinski (ORCID 0000-0001-5635-4906)
- **Affiliation:** Kronos Fusion Energy, a family-owned American company
- **Product line:** Breeder (Hyperion) centrepost, conductor materials; the magnet basis is shared with the burner plug
- **Mirrors:** Harvard Dataverse 10.7910/DVN/QCVFEQ · GitHub https://github.com/KronosFE/kronos-ml
- **License:** code Apache-2.0 · data / figures / text CC-BY-4.0

## What's here
| Path | Contents |
|------|----------|
| `rebco-conductor-and-stabilizer-materials-under-neutron.html` *(folder root)* | the branded, interactive paper |
| `rebco-conductor-and-stabilizer-materials-under-neutron.pdf` *(folder root)* | print-clean PDF export |
| `inputs/KFE-024_public_anchors.json` | the frozen public-canon anchor deck the record verifies against |
| `data/KFE-024_canonical_anchors.csv` | the public canonical parameters, each with its gate serial |
| `data/KFE-024_verification.csv` | the gate validators this paper cites (serial, machine, domain, verdict, card URL) |
| `data/KFE-024_selection.csv` | the two-tape pinning/damage model parameters behind Figure 1 |
| `data/KFE-024_sublattice.csv` | the oxygen-sublattice displacement partition behind Figure 2 |
| `data/KFE-024_stabilizer.csv` | the Kohler magnetoresistance model parameters behind Figure 3 |
| `data/KFE-024_v2o3.csv` | the Mott-transition and protection-trade data behind Figures 4 and 5 |
| `figures/` | Figures 1 to 5, PNG + SVG, + index |
| `scripts/KFE-024_make_figures.py` | regenerates all five figures from `data/` |
| `scripts/KFE-024_verify_canon.py` | fails on any drift from public canon or any missing anchor |
| `scripts/KFE-024_reproduce.ipynb` | one-notebook figure regeneration + canon check |

## Quick start
```bash
cd scripts
python3 KFE-024_make_figures.py     # -> figures/*.png, *.svg
python3 KFE-024_verify_canon.py     # -> canon check
```

## Reproduce
See `KFE-024_REPRODUCE.md`. **Provenance & validation:** `KFE-024_PROVENANCE.md`.
**Related Kronos work:** `KFE-024_RELATED.md`. **Field definitions:** `KFE-024_DATA_DICTIONARY.md`.

## Public-record scope
Public baseline only. No financials, no supply-chain, no CAD, no IP/patent specifics, no roadmap beyond the
public canon timeline, no compute-environment detail. Every performance number is a design target, a model
output, or an inference from public REBCO-irradiation literature; nothing has been fabricated or measured, and
no value is changed from v1. The gate set shipped here is the public physics-and-engineering evidence; internal
build and supply-chain gates are held back by design.

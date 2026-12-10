# KFE-113 - Critical-Materials Buildability for a Spherical-Tokamak Breeder Fleet
**Kronos Fusion Energy - a family-owned American company · Dec 2026 Edition (v2)**

Bottleneck ranking of Li-6 enrichment, beryllium fabrication and REBCO tape supply. Data and code package for the paper above.

- **Paper DOI:** 10.5281/zenodo.24546965  (supersedes v1 10.5281/zenodo.22645786)
- **Authors:** P. I. Ford (ORCID 0000-0003-0395-1752); R. J. Weggel (ORCID 0009-0006-6896-3323); C. F. Weggel (ORCID 0009-0009-1490-8785)
- **Product line:** BREEDER (Hyperion) - a strategic neutron source for tritium, helium-3 and 14 MeV neutrons, not a net-electric plant
- **Mirrors:** Harvard Dataverse 10.7910/DVN/QCVFEQ · GitHub github.com/KronosFE/kronos-ml

## What this establishes
Fleet buildability is posed as a formal coverage and lead-time feasibility problem, with cost held strictly internal and out of
scope. A bill of materials computed by Monte-Carlo volume integration over the exact closing geometry fixes the per-unit inventory
at 12.8 t beryllium, 771 kg of enriched lithium-6, 25 t of tungsten and tungsten carbide, and of order 10^3 km of REBCO tape, and
ranks 90 at% enriched lithium-6 as the single binding long-lead item. The central result is a relaxation: a self-shielding
breeding model makes the tritium-breeding ratio non-monotone in enrichment, peaking near 60 at%, so the 90 at% specification is
over-specified and relaxing it cuts the required separative work by factors of 1.8 to 5.0 with no breeding penalty. Treating the
centrepost as a scheduled consumable converts a bespoke-magnet build risk into a 10 to 15 cartridge-per-year production rate.

## What's here
| Folder | Contents |
|--------|----------|
| `inputs/` | `KFE-113_public_anchors.json` - the frozen public design point, bill of materials, enrichment, separative-work and centrepost anchors |
| `data/`   | the per-unit bill of materials, enrichment-breeding curve, separative-work cascade, centrepost shield trade, lithium-6 supply paths, canonical anchors, and gate records (CSV + JSON) |
| `figures/`| the four paper figures (PNG + SVG) and a figures index |
| `scripts/`| `KFE-113_make_figures.py` (regenerates the figures from the CSVs), `KFE-113_verify_canon.py` (canon + firewall check), `KFE-113_reproduce.ipynb` |

## Reproduce
See `KFE-113_REPRODUCE.md`. In short: `python3 scripts/KFE-113_make_figures.py` regenerates every figure from the CSV anchors.

## Provenance & validation
See `KFE-113_PROVENANCE.md`. Every headline quantity is a frozen anchor (gates SC-BR-1, SC-BR-2, SC-BR-5) in the Kronos Physics
De-Risking Register (KFE-001, DOI 10.5281/zenodo.24546453), independently re-tested and reproduced.

## Related Kronos work
See `KFE-113_RELATED.md`.

## License
Code: Apache-2.0 (`KFE-113_LICENSE`). Data, figures, text: CC-BY-4.0 (`KFE-113_LICENSE-DATA`).

## Firewall
Public baseline only. No cost, pricing or market content; no supply-chain internals, supplier names or quantities beyond the
public source; and no patent or IP-disclosure language. Public contact routes to kronosfusionenergy.com/contact.

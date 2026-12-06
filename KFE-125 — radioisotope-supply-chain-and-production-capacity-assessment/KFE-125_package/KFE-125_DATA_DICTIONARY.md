# Data dictionary, KFE-125

Field definitions for every data file in this package. The Kronos performance values are public-canon anchors; the nuclear
data are established public values cited to their libraries; the supply context is from the open public reviews (see
`KFE-125_PROVENANCE.md`). The comparison and suitability tables are qualitative readings of public attributes, not capacity
data.

## data/KFE-125_canonical_anchors.csv
The public canon, public nuclear-data, and public supply-context anchors used in the record.

| Column | Type | Description |
|--------|------|-------------|
| `class` | enum | `breeder` (public canon), `nuclear-data` (public library value), `context` (public supply review), or `derived` (clearly-labelled order-of-magnitude figure). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (`P_fus`, `Q`, `I_p`, `P_n`, `E_n`, `t_half`, `E_gamma`, `sigma`, `Y`, `S`, ...). |
| `value` | string | The value (e.g. `85.04`, `3.076`, `9.66`, `67.79`, `14.1`, `65.94`, `6.01`, `140.5`, `1.5`, `0.13`, `6.1`). |
| `unit` | string | Unit as written (`MW`, `-`, `MA`, `MeV`, `h`, `keV`, `b`, `%`, `n/s`). |
| `source` | string | The breeder serial (`BR-*`), the public library (`ENDF/B-VIII.0`, `IRDFF-II`, `NNDC/DDEP`), the public review (`OECD/NEA`, `NAS 2016`), or `derived-from-public-canon`. |

## data/KFE-125_energy_map.csv
The production modalities on the neutron-energy axis (log scale). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `modality` | string | n/a | `thermal reactor`, `fast threshold window`, `fusion 14 MeV`. |
| `energy_eV` | number | eV | Representative driving-neutron energy (0.025 for thermal; 9e6 for the window edge; 14.1e6 for the DT line). |
| `region` | enum | n/a | `reactor` or `fusion`. |
| `opens` | string | n/a | The reactions available there (`(n,gamma) + fission`, `(n,2n) (n,p) (n,alpha)`). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-125_modalities.csv
The qualitative comparison of production modalities. Drives Figure 2 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `modality` | string | n/a | `fission reactor`, `capture reactor`, `cyclotron`, `electron linac`, `fusion 14 MeV`. |
| `reaction` | string | n/a | The representative reaction. |
| `spectrum` | string | n/a | `thermal`, `charged`, `photon`, or `fast 14.1 MeV`. |
| `peak_sigma_mb` | string | mb | Public peak production cross section in millibarn where a single one applies; `yield 6.1%` for fission, `-` where not a single cross section. |
| `specific_activity` | string | n/a | `no-carrier-added`, `carrier-added`, `carrier-added (very low)`, or `direct Tc-99m`. |
| `fission_free` | enum | n/a | `yes` or `no`. |
| `heu` | enum | n/a | `yes` (needs HEU historically / legacy) or `no`. |
| `prolif_waste` | enum | n/a | Qualitative proliferation / waste burden: `high` or `low`. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-125_suitability.csv
The qualitative suitability of a 14 MeV neutron source by reaction class. Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `reaction_class` | string | n/a | `(n,2n)`, `(n,p)`, `(n,alpha)`, `(n,gamma)`, `fission`. |
| `suitability` | enum | n/a | Qualitative rating: `high`, `moderate`, `low`, or `not-applicable`. |
| `score_qualitative` | number | 0-1 | A relative bar length for the figure only (0 none to 1 high); a drawing aid, not a measured quantity. |
| `basis` | string | n/a | The public cross-section behaviour behind the rating. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-125_gates.csv  ·  data/KFE-125_gates.json
The public results roster. One row per headline point.

| Column | Type | Description |
|--------|------|-------------|
| `ref` | string | The breeder serial (`BR-*`) or the public source (`ENDF/B-VIII.0`, `NNDC / DDEP`, `OECD/NEA`, `NAS / IAEA`, `scope`). |
| `class` | string | `context`, `breeder`, `nuclear-data`, `process`, `resilience`, `scope`, or `downstream`. |
| `domain` | string | The point's domain (`incumbent-supply`, `energy-axis`, `fission-free`, `reaction-class`, `resilience`, `capacity-scope`, `specific-activity`, `placement`). |
| `title` | string | The point, in plain language. |
| `verdict` | enum | `reproduced` (public context, established public physics, or follows from public canon) or `deferred` (a deliberately qualitative judgement, the scope restriction, or a named limitation). |

## inputs/KFE-125_public_anchors.json
The public-canon, public-nuclear-data, and public-context anchor deck the record verifies against. `require_present` lists
values that MUST appear in the paper HTML; `design_point` and `nuclear_data` carry the anchors with their serials or library
sources; `supply_context` carries the qualitative public supply facts; and `derived_figure` carries the one clearly-labelled
order-of-magnitude source strength that sets the physical setting.

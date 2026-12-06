# Data dictionary, KFE-119

Field definitions for every data file in this package. The Kronos performance values are public-canon anchors; all nuclear
data are established public values cited to their libraries (see `KFE-119_PROVENANCE.md`).

## data/KFE-119_canonical_anchors.csv
The public canon and public nuclear-data anchors used in the record.

| Column | Type | Description |
|--------|------|-------------|
| `class` | enum | `breeder` (public canon), `nuclear-data` (public library value), or `conceptual` (clearly-labelled estimate). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (`P_fus`, `Q`, `I_p`, `P_n`, `E_n`, `t_half`, `E_beta_max`, `sigma`, `TBR`, ...). |
| `value` | string | The value (e.g. `85.04`, `3.076`, `14.1`, `12.32`, `18.6`, `940`, `4.78`, `2.47`, `5330`). |
| `unit` | string | Unit as written (`MW`, `-`, `MA`, `MeV`, `yr`, `keV`, `b`, `percent`, `ppm`, `n per s`). |
| `source` | string | The breeder serial (`BR-*`) or the public library (`ENDF/B-VIII.0`, `IAEA standards`, `NNDC/DDEP`, `IUPAC`, `Abdou/Sawan`) or `derived-from-public-canon`. |

## data/KFE-119_xsec.csv
The breeding and helium-3 cross sections against neutron energy (ENDF/B-VIII.0, IAEA neutron cross-section standards). Drives
Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `energy_eV` | number | eV | Neutron energy. |
| `sigma_6Li_nalpha_b` | number | barn | 6Li(n,alpha)T cross section (1/v; about 940 b thermal). |
| `sigma_3He_np_b` | number | barn | 3He(n,p)T cross section (1/v; about 5330 b thermal). |
| `sigma_7Li_nnalpha_b` | number | barn | 7Li(n,n'alpha)T cross section (zero below the 2.47 MeV threshold; about 0.3 b near 14 MeV). |
| `marker` | string | n/a | `thermal`, `resonance`, `threshold_7Li`, `DT`, or blank. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-119_ingrowth.csv
The tritium decay and helium-3 ingrowth of a held inventory (public 12.32 yr half-life). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `time_yr` | number | yr | Time a tritium atom is held. |
| `tritium_frac` | number | - | Fraction of the held inventory still tritium, exp(-lambda t). |
| `he3_frac` | number | - | Fraction grown into helium-3, 1 - exp(-lambda t). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-119_budget.csv
The conceptual neutron-economy budget per source neutron (illustrative open-literature shares). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | number | n/a | Waterfall step index. |
| `label` | string | n/a | The budget term. |
| `delta` | number | neutrons | Signed change at this step (positive gain, negative loss; zero for source/net). |
| `running` | number | neutrons | Running total per source neutron after this step. |
| `kind` | enum | n/a | `source`, `gain`, `loss`, or `net`. |
| `note` | string | n/a | Plain-language note. Shares are illustrative, not a Kronos breeding ratio. |

## data/KFE-119_decay.csv
The tritium and helium-3 decay data (NNDC, DDEP, NIST). Supports Figure 3 and the visual abstract.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `nuclide` | string | n/a | `H-3 (tritium)` or `He-3`. |
| `half_life` | string | n/a | Half-life value (`12.32` for tritium; `stable` for helium-3). |
| `half_life_unit` | string | n/a | `yr` or `-`. |
| `decay_mode` | string | n/a | `beta-minus` or `none`. |
| `product` | string | n/a | The decay product (`He-3`). |
| `q_value_keV` | string | keV | Decay Q-value. |
| `endpoint_keV` | string | keV | Beta endpoint energy (18.6 keV for tritium). |
| `mean_beta_keV` | string | keV | Mean beta energy (5.7 keV for tritium). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-119_gates.csv  ·  data/KFE-119_gates.json
The public results roster. One row per headline point.

| Column | Type | Description |
|--------|------|-------------|
| `ref` | string | The breeder serial (`BR-*`) or the public source (`ENDF/B-VIII.0`, `NNDC / DDEP`, `Abdou / Sawan`, `conceptual`, `public`). |
| `class` | string | `breeder`, `nuclear-data`, `process`, `estimate`, or `accounting`. |
| `domain` | string | The point's domain (`neutron-source`, `breeding`, `neutron-economy`, `decay`, `ingrowth`, `he3-actor`, `budget`, `ledger`). |
| `title` | string | The point, in plain language. |
| `verdict` | enum | `reproduced` (established public physics, or follows from public canon) or `deferred` (a clearly-labelled conceptual estimate or a named open item). |

## inputs/KFE-119_public_anchors.json
The public-canon and public-nuclear-data anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper HTML; `design_point` and `nuclear_data` carry the anchors with their serials or library sources; and
`conceptual_estimate` carries the clearly-labelled estimates (the source strength and the required breeding-ratio margin).

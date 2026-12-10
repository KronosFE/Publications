# Data dictionary, KFE-118

Field definitions for every data file in this package. The Kronos performance values are public-canon anchors; all activation
and decay data are established public values cited to their libraries (see `KFE-118_PROVENANCE.md`).

## data/KFE-118_canonical_anchors.csv
The public canon and public nuclear-data anchors used in the record.

| Column | Type | Description |
|--------|------|-------------|
| `class` | enum | `breeder` (public canon), `nuclear-data` (public library value), or `conceptual` (clearly-labelled illustrative estimate). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (`P_fus`, `Q`, `I_p`, `P_n`, `E_n`, `sigma`, `t_half`, `t_recycle`). |
| `value` | string | The value (e.g. `85.04`, `3.076`, `14.1`, `0.30`, `0.112`, `37.2`, `312`, `5.27`). |
| `unit` | string | Unit as written (`MW`, `-`, `MA`, `MeV`, `b`, `d`, `h`, `yr`, with the gamma line in parentheses where relevant). |
| `source` | string | The breeder serial (`BR-*`) or the public library (`IRDFF-II`, `ENDF-B-VIII.0`, `NNDC/DDEP`) or `public-literature-illustrative`. |

## data/KFE-118_nuclides.csv
The radionuclide catalogue: the activation products that matter for first-wall and structural materials. Drives Table 1 and
Figure 2 (the timeline rows). Ordered by half-life in the paper.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `nuclide` | string | n/a | The activation product (`Mn-54`, `Co-60`, `W-187`, `Nb-94`, ...). |
| `parent` | string | n/a | The target nuclide it is bred from. |
| `reaction` | string | n/a | The dominant production reaction (e.g. `54Fe(n p)`). |
| `channel_type` | enum | n/a | `(n p)`, `(n a)`, `(n 2n)` (fast threshold) or `(n g)` (moderated capture). |
| `half_life` | number | n/a | Half-life value as written. |
| `half_life_unit` | enum | n/a | `h`, `d` or `yr`. |
| `half_life_yr` | number | yr | Half-life converted to years (used by the decay-relay figure). |
| `gamma_keV` | number | keV | The characteristic gamma energy; `0` for pure beta or X-ray emitters. |
| `timescale` | string | n/a | When the product matters (`first day`, `weeks`, `months`, `years`, `long-lived`). |
| `source_element` | string | n/a | The element the product comes from, flagged `(tramp)` or `(impurity)` where applicable. |
| `material_class` | string | n/a | The material class the product chiefly concerns. |
| `role` | string | n/a | Plain-language role (shutdown-dose driver, waste-class driver, decay heat, ...). |
| `data_source` | string | n/a | `NNDC/DDEP`. |
| `timeline` | enum | n/a | `yes` if the nuclide is plotted in the shutdown-dose relay figure, else `no`. |

## data/KFE-118_channels.csv
The dominant activation reactions and their public cross sections. Drives Table 2 and Figure 1 (channels, fast rows).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `reaction` | string | n/a | The nuclear reaction (e.g. `54Fe(n p)54Mn`). |
| `product` | string | n/a | The product nuclide. |
| `channel_type` | enum | n/a | `(n p)`, `(n a)`, `(n 2n)` or `(n g)`. |
| `spectrum` | string | n/a | `fast 14.1 MeV` (threshold) or `thermal` (moderated capture). |
| `sigma_b` | number | b | Cross section in barn (14.1 MeV value for fast rows, thermal value for capture rows). |
| `sigma_unit` | string | n/a | `b`. |
| `driver_element` | string | n/a | The element the channel acts on. |
| `data_source` | string | n/a | `IRDFF-II/ENDF-B-VIII.0` (fast) or `ENDF-B-VIII.0` (capture). |
| `note` | string | n/a | Plain-language role of the product. |

## data/KFE-118_materials.csv
The material-class activation ranking. Drives Figure 3 (materials). All timescales are clearly-labelled illustrative figures
from the public literature, not Kronos inventories.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `rank` | number | n/a | 1 (lowest activation burden) to 6 (highest). |
| `material` | string | n/a | The material class. |
| `matrix` | string | n/a | The elemental matrix. |
| `role` | string | n/a | The component role the class serves. |
| `dominant_early_nuclide` | string | n/a | The product that dominates the early handling dose. |
| `dominant_long_nuclide` | string | n/a | The product(s) that set the long-lived tail. |
| `time_to_recycle_yr` | number | yr | Illustrative time to a hands-on recycling / clearance level (order of magnitude). |
| `recycle_class` | enum | n/a | `low`, `low-to-moderate`, `moderate`, `high` or `very high`. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-118_gates.csv  -  data/KFE-118_gates.json
The public results roster. One row per headline point.

| Column | Type | Description |
|--------|------|-------------|
| `ref` | string | The public source (`NNDC / DDEP`, `IRDFF-II / ENDF`, `public literature`) or `scope`. |
| `class` | string | `nuclear-data`, `process`, `ranking`, `estimate` or `engineering`. |
| `domain` | string | The point's domain (`channels`, `spectrum`, `shutdown-dose`, `waste-class`, `reduced-activation`, `materials`, `clearance`, `inventory`). |
| `title` | string | The point, in plain language. |
| `verdict` | enum | `reproduced` (established public physics, or follows from public data and canon) or `deferred` (a clearly-labelled illustrative estimate or a named open item). |

## inputs/KFE-118_public_anchors.json
The public-canon and public-nuclear-data anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper HTML; `design_point` carries the breeder anchors with their serials; `activation_channels` and `decay_data`
carry the public cross sections and decay data with their library sources; and `illustrative_estimate` carries the
clearly-labelled material ranking and clearance timescale.

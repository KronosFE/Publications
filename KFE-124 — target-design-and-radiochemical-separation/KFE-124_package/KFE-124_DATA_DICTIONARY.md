# Data dictionary, KFE-124

Field definitions for every data file in this package. The Kronos performance values are public-canon anchors; all half-lives
are established public values from the NNDC and DDEP decay evaluations, and the target and separation content is established
public radiochemistry (see `KFE-124_PROVENANCE.md`).

## data/KFE-124_canonical_anchors.csv
The public canon and product half-life anchors used in the record.

| Column | Type | Description |
|--------|------|-------------|
| `class` | enum | `breeder` (public canon), `nuclear-data` (public half-life), or `conceptual` (clearly-labelled estimate). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (`P_fus`, `Q`, `I_p`, `P_n`, `E_n`, `t_half`, `S`, ...). |
| `value` | string | The value (e.g. `85.04`, `3.076`, `14.1`, `65.94`, `6.01`, `6.647`, `61.83`, `9.92`, `11.43`, `5.271`). |
| `unit` | string | Unit as written (`MW`, `-`, `MA`, `MeV`, `h`, `d`, `yr`, `n/s`). |
| `source` | string | The breeder serial (`BR-*`) or the public library (`NNDC/DDEP`) or `derived-from-public-canon`. |

## data/KFE-124_targets.csv
The per-product target material, reaction and separation strategy. Drives Table 1.

| Column | Type | Description |
|--------|------|-------------|
| `product` | string | The product nuclide or generator pair (`Mo-99 / Tc-99m`, `Lu-177 (indirect)`, `Lu-177 (direct)`, `Cu-67`, `Ac-225 / Ra-223`, `Co-60`). |
| `target_material` | string | The enriched target material and form (metal or oxide). |
| `reaction` | string | The production reaction. |
| `product_vs_target` | string | Whether the product is the same element, a different element, an adjacent lanthanide, or an actinide / alkaline earth relative to the target. |
| `separation_needed` | string | `no (...)`, `yes`, `yes (demanding)`, or `yes (most demanding)`. |
| `established_method` | string | The established separation or delivery method. |
| `specific_activity` | string | `carrier-added` or `no-carrier-added`. |
| `route_paper` | string | The sibling route record (`KFE-116`, `KFE-117`, `KFE-121`, `KFE-122`). |

## data/KFE-124_heat.csv
The conduction-limited centre-line temperature rise of a cooled slab target (delta T = q''' L^2 / 2k, q''' of order
10 W cm^-3). Drives the heat figure. An illustrative generic estimate, not a measured Kronos target temperature.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `half_thickness_mm` | number | mm | Target half-thickness L. |
| `dT_oxide_k5_K` | number | K | Centre-line temperature rise for a low-conductivity oxide / ceramic target (k about 5 W m^-1 K^-1). |
| `dT_lanthanide_k40_K` | number | K | Centre-line temperature rise for a lanthanide metal target (k about 40). |
| `dT_metal_k140_K` | number | K | Centre-line temperature rise for a high-conductivity metal target (k about 140). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-124_separation.csv
The per-process decontamination factor range of the three mature separation families. Drives the separation figure.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `method` | string | n/a | Separation family (`Ion-exchange chromatography`, `Solvent extraction`, `Extraction chromatography`). |
| `df_low` | number | - | Low end of the per-process decontamination factor. |
| `df_high` | number | - | High end of the per-process decontamination factor. |
| `typical_use` | string | n/a | The products and separations the family is typically used for. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-124_decaytime.csv
The product half-lives used for the processing-time penalty (f = (1/2)^(t/T_half)). Drives the decaytime figure.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `nuclide` | string | n/a | Product nuclide (`Tc-99m`, `Mo-99`, `Cu-67`, `Lu-177`, `Ac-225`, `Ra-223`, `Co-60`). |
| `half_life_h` | number | h | Half-life in hours (for the figure x-axis). |
| `half_life_display` | string | n/a | Half-life in its natural units (`6.01 h`, `6.647 d`, `5.271 yr`, ...). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-124_gates.csv  ·  data/KFE-124_gates.json
The public results roster. One row per headline point.

| Column | Type | Description |
|--------|------|-------------|
| `ref` | string | The breeder serial (`BR-*`) or the public source (`IAEA`, `public`, `NNDC / DDEP`, `conceptual`). |
| `class` | string | `target`, `separation`, `downstream`, or `engineering`. |
| `domain` | string | The point's domain (`target-forms`, `enrichment`, `method-families`, `decontamination`, `processing-time`, `element-pairing`, `heat-removal`, `open-items`). |
| `title` | string | The point, in plain language. |
| `verdict` | enum | `reproduced` (established public engineering or radiochemistry, or follows from public nuclear data) or `deferred` (a clearly-labelled conceptual design item or a named open engineering task). |

## inputs/KFE-124_public_anchors.json
The public-canon and product half-life anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper HTML; `design_point` and `nuclear_data` carry the anchors with their serials or library sources; and
`conceptual_estimate` carries the two clearly-labelled closed-form figures (the conduction-limited target temperature and the
processing-time fraction).

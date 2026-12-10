# Data dictionary, KFE-122

Field definitions for every data file in this package. The Kronos performance values are public-canon anchors; all nuclear
data are established public values cited to their libraries (see `KFE-122_PROVENANCE.md`).

## data/KFE-122_canonical_anchors.csv
The public canon and public nuclear-data anchors used in the record.

| Column | Type | Description |
|--------|------|-------------|
| `class` | enum | `breeder` (public canon), `nuclear-data` (public library value), or `conceptual` (clearly-labelled estimate). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (`P_fus`, `Q`, `I_p`, `P_n`, `E_n`, `sigma`, `RI`, `t_half`, `E_beta`, `E_gamma`, `SA`, `a`, `S`, ...). |
| `value` | string | The value (e.g. `85.04`, `3.076`, `14.1`, `37.2`, `5.27`, `1.173`, `1.332`, `954`, `1130`). |
| `unit` | string | Unit as written (`MW`, `-`, `MA`, `MeV`, `b`, `yr`, `Ci per g`, `%`, `n/s`). |
| `source` | string | The breeder serial (`BR-*`) or the public library (`Mughabghab`, `ENDF-B-VIII.0`, `IRDFF-II`, `NNDC/DDEP`, `IUPAC`) or `derived-from-public-canon` / `conceptual-from-public-sigma`. |

## data/KFE-122_xsec.csv
The 59Co(n,gamma)60Co excitation function (ENDF/B-VIII.0; Mughabghab). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `energy_eV` | number | eV | Neutron energy, from thermal (0.0253 eV) to 14.1 MeV. |
| `sigma_barn` | number | barn | Capture cross section at that energy (about 37.2 b at thermal, of order 1 mb at 14 MeV). |
| `marker` | string | n/a | `thermal`, `DT` (14.1 MeV), or blank. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-122_routes.csv
The capture-made industrial and sterilization radionuclides. Drives Figure 2 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `product` | string | n/a | The product radionuclide (`Co-60`, `Ir-192`, `Tm-170`, `Se-75`, `Cs-137`). |
| `reaction` | string | n/a | The production reaction. |
| `thermal_sigma_b` | string | b | Thermal capture cross section in barn; `-` for the fission product Cs-137 (no capture route). |
| `half_life` | number | n/a | Product half-life value. |
| `half_life_unit` | enum | n/a | `yr` or `d`. |
| `use` | string | n/a | The typical industrial use. |
| `fusion_makeable` | enum | n/a | `yes` (a moderated field can make it) or `no` (fission only). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-122_decay.csv
The cobalt-60 to nickel-60 decay scheme (NNDC, DDEP). Supports Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `nuclide` | string | n/a | `Co-60`, `Ni-60-level`, `Ni-60`. |
| `half_life` | string | n/a | Half-life value, or `prompt` / `stable`. |
| `half_life_unit` | enum | n/a | `yr` or `-`. |
| `decay_mode` | string | n/a | `beta-minus`, `gamma`, or `-`. |
| `product` | string | n/a | The decay product or level. |
| `key_emission_MeV` | string | MeV | The characteristic emission (0.318 MeV beta endpoint; 1.173 and 1.332 MeV gammas). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-122_buildup.csv
The conceptual cobalt-60 specific activity against irradiation time (A(t) = N sigma phi (1 - e^-lambda t)). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `time_yr` | number | years | Irradiation time. |
| `buildup_frac` | number | - | Fraction of saturation reached, 1 - e^-lambda t, with the 5.27-year half-life. |
| `SA_flux1e13_Ci_per_g` | number | Ci per g | Specific activity at a thermal flux of order 1e13; a clearly-labelled order-of-magnitude estimate. |
| `SA_flux1e14_Ci_per_g` | number | Ci per g | Specific activity at a thermal flux of order 1e14; a clearly-labelled order-of-magnitude estimate, not a plant capacity. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-122_gates.csv  ·  data/KFE-122_gates.json
The public results roster. One row per headline point.

| Column | Type | Description |
|--------|------|-------------|
| `ref` | string | The breeder serial (`BR-*`) or the public source (`ENDF/B-VIII.0`, `Mughabghab`, `NNDC / DDEP`, `conceptual`). |
| `class` | string | `breeder`, `nuclear-data`, `process`, `estimate`, `downstream`, or `engineering`. |
| `domain` | string | The point's domain (`neutron-source`, `spectrum`, `cross-section`, `decay-chain`, `fission-free`, `buildup`, `specific-activity`, `open-items`). |
| `title` | string | The point, in plain language. |
| `verdict` | enum | `reproduced` (established public physics, or follows from public canon) or `deferred` (a clearly-labelled conceptual estimate or a named open item). |

## inputs/KFE-122_public_anchors.json
The public-canon and public-nuclear-data anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper HTML; `design_point` and `nuclear_data` carry the anchors with their serials or library sources; and
`conceptual_estimate` carries the two clearly-labelled order-of-magnitude figures (source strength and specific-activity
buildup).

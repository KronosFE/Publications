# Data dictionary, KFE-005

Field definitions for every data file in this package. All values are public-canon anchors, each design
targets, model outputs, or inferences from public REBCO literature; none is a measurement.

## data/KFE-005_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` · `burner` · `conductor` · `host` · `benchmark`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `B_peak`, `p_mag`, `t_req`, `eps_irr`). `-` if none. |
| `value` | string | Frozen public value (ladders kept as written, e.g. `115/279/358`). |
| `unit` | string | Unit as written. `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. `-` for public-literature benchmarks. |

## data/KFE-005_verification.csv
The public gate validators this paper cites (physics-and-engineering set). One row per gate.
| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BU-L1-A2`). |
| `machine` | enum | `breeder` · `burner` · `shared`. |
| `domain` | string | `structural` · `damage` · `materials` · `twin` · `sensing`. |
| `title` | string | The gate's question, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) · `revised` (updated to the current freeze). |
| `validator_url` | string | The live-recompute card for the gate. |

## data/KFE-005_field_envelope.csv  (Figure 1)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `label` | string | , | Magnet or demonstration name. |
| `field_T` | number | T | Field value. |
| `fraction_Bc2` | number | , | Field as a fraction of the REBCO upper critical field (blank for demonstrations). |
| `kind` | enum | , | `operating` · `capability` · `demonstrated` · `material_limit`. |

## data/KFE-005_pmag_reinforcement.csv  (Figure 2)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `field_T` | number | T | Plug field. |
| `p_mag_MPa` | number | MPa | Magnetic pressure B^2/2mu0 at that field (frozen anchor). |
| `t_req_m` | number | m | Required reinforced wall from the Lamé budget at that field (frozen anchor). |
| `note` | string | , | Label. |

## data/KFE-005_strain_envelope.csv  (Figure 3)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | , | `reference_no_preload` · `reference_graded` · `with_thermal_vertical` · `irreversible_limit`. |
| `field_T` | number | T | The field the anchor is quoted at (blank for the field-independent limit). |
| `strain_pct` | number | % | Peak REBCO hoop strain (frozen anchor). |
| `note` | string | , | What the anchor is. |

Only the 26.49 T points and the 0.40 % limit are frozen register anchors (SC-BR-4). The field-swept envelope
between fields is a model: peak hoop strain scales with the magnetic pressure as (B / 26.49)^2 from the frozen
anchor. `make_figures.py` draws that B^2 scaling; it does not change any anchor.

## data/KFE-005_loadline.csv  (Figure 4)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `magnet` | string | , | `Breeder centrepost` · `Burner plug`. |
| `load_fraction` | number | , | Operating load fraction I_op/I_c (frozen anchor). |
| `dT_K` | number | K | Current-sharing temperature margin (frozen anchor). |
| `field_T` | number | T | The magnet's field. |
| `gate` | string | , | Gate serial. |

## inputs/KFE-005_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper; `forbid_present` lists internal values that must NOT. Grouped `breeder_centrepost`,
`burner_plug`, `conductor`, `host_design_point`, `benchmarks_public`; each anchor carries `value`, `unit` and
`gate`.

## figures/KFE-005_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

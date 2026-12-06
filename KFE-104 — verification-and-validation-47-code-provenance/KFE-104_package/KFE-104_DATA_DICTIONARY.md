# Data dictionary, KFE-104

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the frozen
baseline.

## data/KFE-104_anchors.csv
The frozen anchor set the regression suite reproduces. One row per anchor.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` (Hyperion), `burner` (D-3He tandem mirror), or `verification` (a V&V quantity). |
| `anchor` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (`Q`, `P_fus`, `I_p`, `delta`, `kappa`, `B_0`, `B_cp`, `R_0`, `A`, `TBR`, `f_n`, `Q_E`, `B_plug`, `eta_DEC`, `p_obs`, `gamma`, `n_pass`). |
| `frozen_value` | string | Frozen public value (signs and notation kept as written, e.g. `3.076`, `85.04`, `-0.30`, `1.1775`, `2.02`, `19/19`). |
| `unit` | string | Unit as written (`MW`, `MA`, `T`, `m`, `%`, `a-units`). `-` if dimensionless. |
| `evidence_tag` | enum | `[D]` derived (solver output, regenerable), `[T]` declared (assumed input), `[R]` retrieved (literature), `[Q]` open (uncertain). |
| `tier` | enum | Reproduction tier: `Tier-1` byte-identical, `Tier-2` within tolerance, `-` for a declared input not regenerated. |
| `gate` | string | Gate serial the value resolves to in the register. |

## data/KFE-104_xlib.csv
The cross-library net tritium-breeding ratio at the two beryllium-multiplier splits. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `blanket_split` | string | n/a | Beryllium-multiplier split (`Be 0.65`, `Be 0.80`). |
| `endf_b_viii_0_local` | number | - | Net TBR computed locally on the ENDF/B-VIII.0 library. |
| `fendl_3_2_cloud` | number | - | Net TBR from the original cloud FENDL-3.2 evaluation. |
| `delta` | number | - | ENDF minus FENDL (signed). |
| `within_mc_error` | enum | n/a | `yes` if the difference is below the combined Monte-Carlo relative error. |
| `gate` | string | n/a | Gate serial (BR-L2-A7). |

## data/KFE-104_mms.csv
The method-of-manufactured-solutions grid sequence for the Grad-Shafranov operator. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `grid_n` | number | cells | Grid resolution (uniform refinement, ratio 2). |
| `h_spacing` | number | - | Characteristic grid spacing h. |
| `l2_error` | number | - | Discrete L2 error of the manufactured solution. |
| `pairwise_observed_order` | number | - | Observed order of accuracy from this grid and the next coarser one (blank for the coarsest). Approaches 2.02 as h decreases. |
| `gate` | string | n/a | Gate serial (KX-L1-A6). |

## data/KFE-104_verdict.csv
The verdict distribution over the completed public gates. Drives Figure 3.

| Column | Type | Description |
|--------|------|-------------|
| `verdict` | enum | `reproduced`, `estimated`, `derived`, `delivered`, `revised`. |
| `count` | number | Number of gates with that verdict. |
| `of_completed_public` | number | Denominator (328 completed public gates). |
| `highlight` | enum | `yes` for the `revised` class (shown in plasma pink as the process correcting its own numbers). |
| `gate` | string | Gate serial (KX-L1-A6). |
| `note` | string | Context. |

## data/KFE-104_codes.csv
The computational-provenance catalog: the community-benchmarked solvers, their verification role, and the reference benchmark each
fresh build is checked against.

| Column | Type | Description |
|--------|------|-------------|
| `code` | string | Code name (with the library in parentheses where relevant). |
| `role_in_register` | string | What the code computes in the register. |
| `reference_benchmark` | string | The benchmark or cross-check a fresh build is verified against. |
| `gate` | string | Representative gate serial. |

## data/KFE-104_gates.csv  ·  data/KFE-104_gates.json
The public verification gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (`KX-L1-A6` formal V&V; `KX-L1-A10` anchor regression; `BR-L2-A7` cross-library net TBR; `BR-L2-A17` byte-tight solver reproduction; `KX-L1-A20`/`KX-L1-A12` learned-surrogate gates; `KX-L1-A7` extrapolation ledger; `BU-L1-A1` burner design point). |
| `machine` | enum | `breeder`, `burner`, or `cross-cutting`. |
| `layer` | string | Evidence layer: `L1` design-point/formal, `L2` high-fidelity transport-driven, `SX` structural/edge analysis. |
| `domain` | string | Result domain (`formal-vv`, `anchor-regression`, `cross-library-neutronics`, `byte-for-byte-solver`, `learned-surrogate`, `extrapolation-ledger`, `design-point`, `edge-detachment`, `model-form-uncertainty`). |
| `title` | string | The gate's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched under the two-tier predicate) or `open` (an honest [Q]-tagged gap named rather than filled). |

## inputs/KFE-104_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the paper.
Grouped `breeder_design_point`, `burner_design_point`, `code_verification`, `anchor_regression`, `cross_library_tbr`,
`byte_for_byte`, `learned_surrogates`, `campaign_catalog`, `model_form`, `extrapolation`; each anchor carries `value`, `unit`, and
`gate`. The DOI field is the headline v2 DOI. The triangularity value is written with a Unicode minus in the paper and is
intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-104_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

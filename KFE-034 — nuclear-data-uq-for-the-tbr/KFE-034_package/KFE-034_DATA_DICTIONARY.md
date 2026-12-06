# Data dictionary, KFE-034

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline.

## data/KFE-034_gates.csv  ·  data/KFE-034_gates.json
The public nuclear-data UQ gate roster. One row per gate entry.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR` = breeder; `L1` reduced-order design point, `L2` high-fidelity. `BR-L2-A28` is the nuclear-data uncertainty gate; `BR-L1-A12` is the design point. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Analysis domain (`neutronics`, `verification`, `methodology`, `physics`, `equilibrium`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-034_channels.csv
The channel-resolved model-form spread at 14.06 MeV (gate BR-L2-A28). Drives Figure 1 and the sortable paper table.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | Reaction channel (e.g. `Li-7(n,n't)`, `Be-9(n,2n)`, `W-184(n,2n)`, `W-184(n,gamma)`). |
| `role` | string | n/a | Physical role (`tritium (light)`, `multiplier (light)`, `multiplier (structural)`, `capture (trace)`). |
| `class` | enum | n/a | `load-bearing` (a light breeding channel that sets the error bar), `structural`, or `trace`. |
| `talys_mb` | number | mb | TALYS default-model cross-section at 14.06 MeV. |
| `endf_mb` | number | mb | ENDF/B-VIII.0 evaluated cross-section at 14.06 MeV. |
| `deviation_pct` | number | % | Model-form deviation d = (TALYS - ENDF) / ENDF. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-034_plane.csv
The sensitivity and spread coordinates per channel (gate BR-L2-A28). Drives Figure 2. Sensitivities other than
Li-6(n,t) are representative (schematic), consistent with published DEMO sensitivity/uncertainty studies.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | Reaction channel, including `Li-6(n,t)` (the evaluated-standard producer) and `Fe(n,gamma)` (a parasitic capture). |
| `sensitivity` | number | - | Representative TBR sensitivity magnitude |S|. Li-6(n,t) 0.86 is the frozen anchor; the others are representative (schematic). |
| `spread_pct` | number | % | Model-form spread (frozen gate value, except Li-6(n,t) carried at its few-per-cent evaluated class). |
| `group` | enum | n/a | `standard` (evaluated standard), `model-risk` (the two light channels that set the error bar), or `structural`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context, including which values are representative/schematic. |

## data/KFE-034_bands.csv
The fractional tolerance on the TBR by source (gate BR-L2-A28). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `source` | string | n/a | The uncertainty source (`code path (ENDF/B-VIII.0 vs FENDL-3.2)`, `evaluated covariance (light standards)`, `model-form (no-evaluation proxy)`). |
| `spread_pct` | number | % | The fractional tolerance on the TBR from that source. The model-form row carries 60 as the representative midpoint of the 55 to 66% light-channel band. |
| `kind` | enum | n/a | `code-path`, `evaluated`, or `model-form`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-034_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `sigma_7t_ENDF`, `d_Be`, `f_light`, `TBR_anchor`). `-` if none. Reaction notations use a vertical bar for the comma (e.g. `Li-7(n|n't)`) to keep the CSV one value per column. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-66.1`, `1.2e8`, `7.0e14`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `MeV`, `mb`, `%`, `n cm^-2 s^-1`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-034_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `channel_spread`, `variance_partition`, `tolerance_bands`, `transport`,
`physics`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity
value is written with a Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a
false ASCII substring miss.

## figures/KFE-034_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

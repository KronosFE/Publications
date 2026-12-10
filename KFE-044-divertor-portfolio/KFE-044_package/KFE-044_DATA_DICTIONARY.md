# Data dictionary, KFE-044

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-044_gates.csv  ·  data/KFE-044_gates.json
The public divertor gate roster for the stacked-detachment portfolio. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `HX-14`, `BR-SX-09`). `BR` = breeder; `HX` = cross-check / reduced-order engine; `P3` = thermal-hydraulics. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order / anchor; `L2` high-fidelity or portfolio solve. |
| `domain` | string | Physics domain (`reduced-order`, `edge`, `equilibrium`, `portfolio`, `thermal`, `anchor`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-044_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `lambda_q`, `q_par`, `c_Ar`). `-` if none. |
| `value` | string | Frozen public value (ranges and inequalities kept as written). |
| `unit` | string | Unit as written (`MW/m2`, `GW/m2`, `mm`, `MA`, `T`, `%`, `C`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-044_seed_ladder.csv
The argon-seed ladder for Figure 1 (gates BR-L2-A11-SUM, BR-SX-09). One row per rung.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | number | n/a | Ordinal along the ladder (1 = single null ... 4 = full stack). |
| `geometry` | string | n/a | Divertor configuration. |
| `seed_fraction_pct` | number | % | Representative required argon seed to detach. |
| `seed_label` | string | n/a | The value as written (ranges kept, e.g. `2 to 3%`). |
| `g_stack` | number | - | The composed flux-spreading factor of the stacked geometry. |
| `g_stack_label` | string | n/a | The flux-spreading factor as written (e.g. `~8x`). |
| `closure_prob_pct` | string | % | Monte-Carlo probability the seed closes at or below 0.5% (blank for the single-null reference). |
| `closure_label` | string | n/a | The closure probability as written. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-044_target_flux.csv
The target-flux cascade for Figure 2: the parallel heat flux and the attached target loads against the limit.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `stage` | number | n/a | Ordinal (1 = parallel flux ... 4 = engineering limit). |
| `label` | string | n/a | Human-readable stage name. |
| `value` | number | MW/m2 | Heat load in MW/m2 (the parallel flux is given in MW/m2 = 27400 for a common axis). |
| `unit` | string | n/a | `MW/m2`. |
| `note` | string | n/a | Context. |

## data/KFE-044_montecarlo.csv
The Monte-Carlo closure probability for Figure 3 (gate BR-SX-09, N = 4000). One row per configuration.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `config` | number | n/a | Ordinal (1 = Super-X alone ... 3 = full stack). |
| `config_label` | string | n/a | Divertor configuration. |
| `closure_prob_pct` | number | % | Probability the required argon seed closes at or below 0.5%. |
| `required_seed_pct` | number | % | Representative required argon seed for that configuration. |
| `g_stack` | number | - | The composed flux-spreading factor. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-044_cross_method.csv
The four-code one-dimensional cross-verification.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `method` | string | n/a | The one-dimensional treatment. |
| `code` | string | n/a | Code / implementation. |
| `q_par_GWm2` | number | GW/m2 | The throat parallel heat flux at which the method is evaluated (blank where not flux-specific). |
| `required_seed` | string | n/a | Required seed or detachment conclusion. |
| `note` | string | n/a | Context. |

## inputs/KFE-044_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `exhaust_requirement`, `seed_ladder`, `monte_carlo_closure`,
`double_null_split`, `cross_method`, `second_path_flowing_lithium`, `cfd_cassette`, `open_confirmation`; each
anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI.

## figures/KFE-044_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

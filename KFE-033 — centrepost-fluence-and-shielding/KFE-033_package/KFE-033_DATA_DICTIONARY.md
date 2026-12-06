# Data dictionary, KFE-033

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline.

## data/KFE-033_gates.csv  ·  data/KFE-033_gates.json
The public centrepost life-limiter gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR` = breeder; `L1` reduced-order, `L2` high-fidelity; `SX`/`SXD` strengthening and design sub-series; `KX` current-window; `BOM` admissibility. The serials resolve in the Physics De-Risking Register (KFE-001). |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Analysis domain (`design-point`, `damage-reference`, `fluence-shielding`, `rebco-ceiling`, `cascade-md`, `cartridge-life`, `current-window`, `cadence`, `availability`, `radial-budget`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an open engineering item named openly, not yet closed). |

## data/KFE-033_trade.csv
The fast-fluence / net-TBR shield trade over the inboard-standoff split at the 9.66 MA design point. Drives Figures 1
and 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `wc_cm` | number | cm | Tungsten-carbide inboard-shield thickness (the scan variable), over the fixed 45 cm standoff. |
| `mantle_cm` | number | cm | Lithium breeding-mantle build, `45 - wc_cm`. |
| `phi_fast_fpy` | number | n/m2/fpy | Centrepost fast-neutron fluence rate (E > 0.1 MeV) at the peak-tape monitor cell. |
| `net_tbr` | number | - | Net 1-D radial tritium breeding ratio on the 14.06 MeV spectrum. |
| `life_1e22_fpy` | number | fpy | Centrepost life to the 1e22 n/m2 (conservative) fluence ceiling. |
| `life_fischer_fpy` | number | fpy | Centrepost life to the REBCO onset ceiling 3.9e22 n/m2 (the binding retirement criterion). |
| `life_1e23_fpy` | number | fpy | Centrepost life to the 1e23 n/m2 (optimistic) fluence ceiling. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-033_removal.csv
The effective removal coefficient by shield-depth interval (gate BR-L1-A13b). Annotates Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `interval_cm` | string | cm | Shield-depth interval over the standoff. |
| `x0_cm` / `x1_cm` | number | cm | Interval bounds. |
| `sigma_r_eff_cm1` | number | 1/cm | Effective removal coefficient over the interval; hardens with depth as buildup is removed. |
| `efold_cm` | number | cm | e-folding length (1 / sigma_r_eff). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-033_cadence.csv
The replacement cadence and swap-limited fleet availability at the two operating points (gates SC-BR-2, BR-SX-12,
BR-SX-18, BR-SX-16). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `operating_point` | enum | n/a | `design` (9.66 MA) or `mid-current` (8.78 MA). |
| `I_p_MA` | number | MA | Plasma current at the operating point. |
| `cadence_fpy` | number | fpy | Cartridge life that sets the swap interval. |
| `swaps_fpy` | number | swaps/fpy | Analytic replacement cadence (1 / cadence_fpy). |
| `swaps_cad_fpy` | number | swaps/fpy | 3-D CAD-regression cadence (BR-SX-12 at design). |
| `availability` | number | - | Swap-limited fleet availability. |
| `reference_cf` | number | - | Continuous-duty capacity-factor target (0.69) for comparison. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-033_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Phi_bare`, `Sigma_r_deep`, `T_c`, `I_lo`, `A_design`). `-` if none. |
| `value` | string | Frozen public value (ranges, signs, and exponents kept as written, e.g. `-0.30`, `3.9e22`, `2.928e25`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `cm`, `MW/m2`, `dpa/fpy`, `n/m2`, `n/m2/fpy`, `fpy`, `1/cm`, `swaps/fpy`, `MPa`, `keV`, `x` for a factor). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-033_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `damage_reference`, `shield_trade`, `rebco_ceiling`, `cartridge_life`,
`current_window`, `cadence_availability`, `radial_budget`; each anchor carries `value`, `unit`, and `gate`. The DOI
field is the headline v2 DOI. The triangularity value is written with a Unicode minus in the paper and is
intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-033_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file(s) the figure is generated from. |

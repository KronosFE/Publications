# Data dictionary, KFE-065

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-065_gates.csv  ·  data/KFE-065_gates.json
The public central-cell gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `AG-DR-03`, `BU-L2-A5`, `KX-L1-A5-BU`). `BU` = burner; `AG` = Aegis / anchor-cell; `KX` = cross-machine; `L1` reduced-order, `L2` higher-fidelity kinetic, `DR` de-risk reduced-MHD. A suffix (e.g. `KX-L1-A5-BU`) marks a machine slice. |
| `machine` | enum | `burner` or `cross` (a cross-machine result). |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `DR`). |
| `domain` | string | Physics domain (`mhd-stability`, `microstability`, `plug-potential`, `uncertainty`, `sensitivity`, `geometry`, `radial-transport`, `equilibrium`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the carried-open radial channel or a secondary caveat, named openly). |

## data/KFE-065_canonical_anchors.csv
The frozen central-cell stability, potential, robustness and transport anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `beta_c`, `theta_lc`, `gamma/omega_ci`, `e phi_c/T_e`, `phi_i`, `Q_E`, `tau_perp^gB`). |
| `value` | string | Frozen public value (signs, exponents and ranges kept as written, e.g. `0.55`, `1.82`, `27.8`, `0.037`, `2.77`, `1.317`). |
| `unit` | string | Unit as written (`-`, `T`, `keV`, `deg`, `%`, `x`, `s`, `cm`, `m`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-065_mhd_beta.csv
The MHD interchange/ballooning operating-pressure gate (gate AG-DR-03). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `label` | string | n/a | The reference point (`central-cell operating beta_c`, `gas-dynamic trap (demonstrated)`, `hard ideal limit`). |
| `beta` | number | - | Normalised plasma pressure (0.55 operating, 0.60 demonstrated, 1.00 limit). |
| `kind` | enum | n/a | `operating`, `demonstrated`, `limit`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-065_dclc.csv
The DCLC loss-cone growth rate versus warm-fill fraction (gate BU-L2-A5). Drives the left panel of Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `warm_fill_pct` | number | % | Warm-plasma fill fraction. |
| `growth_rate_arb` | number | arb. | DCLC growth rate (arbitrary units; falls monotonically, crosses zero near 5.9 percent). |
| `computed` | enum | n/a | `yes` for the two computed points (positive at 4 percent, essentially zero at 6.25 percent), else `no` (shape-preserving interpolation). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-065_aic.csv
The AIC growth-rate map versus warm-fill fraction (gates BU-L2-A7, AG-CX-07). Drives the right panel of Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `warm_fill_pct` | number | % | Warm-plasma fill fraction (0, 3, 6.25, 10). |
| `gamma_over_omega_ci` | number | - | Normalised AIC growth rate (flat near 0.037). |
| `sigma` | number | - | One-sigma uncertainty (0.003). |
| `R2` | number | - | Fit quality of the PIC growth-rate extraction (at least 0.987). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-065_uq.csv
The 40,000-sample global-UQ summary of the engineering gain (gate KX-L1-A5-BU). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | The reported UQ quantity (samples, Q_E mean and spread, P(Q_E>1), failed evaluations, dominant driver and its correlation, and the UQ output means versus the frozen anchors). |
| `value` | string | mixed | The value (for example `1.317`, `0.14`, `1.000`, `beta_c`, `0.93`). |
| `unit` | string | n/a | Unit as written (`-`, `%`, `MW`, `keV`). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-065_sideways.csv
The central-cell cross-field (sideways) transport budget (gate BU-L2-A6).

| Column | Type | Description |
|--------|------|-------------|
| `quantity` | string | The quantity (ion temperature, field, thermal gyroradius, design minor radius, normalised gyroradius, Bohm and gyro-Bohm sideways confinement times, and the scale separation). |
| `symbol` | string | Symbol as written (e.g. `rho_i`, `a`, `rho_*`, `tau_perp^B`, `tau_perp^gB`). |
| `value` | string | Frozen value. |
| `unit` | string | Unit as written (`keV`, `T`, `cm`, `m`, `s`, `-`, `m2/s`). |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## inputs/KFE-065_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `mhd_gate`, `microstability`, `ambipolar_potential`, `geometry`, `global_uq`, `sideways_budget`, `codes`;
each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The plug density ratio 16, the
ion temperature 90 keV and the mirror-throat field 17 T are too generic for a substring match and are intentionally
omitted from `require_present`.

## figures/KFE-065_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file(s) the figure is generated from. |

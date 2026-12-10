# Data dictionary, KFE-013

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-013_gates.csv  ·  data/KFE-013_gates.json
The public edge gate roster for the power-handling study. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `HX-14`, `BR-L2-A21`). `BR` = breeder; `HX` = cross-check / reduced-order engine. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order / boundary condition; `L2` high-fidelity converged solve. |
| `domain` | string | Physics domain (`edge`, `equilibrium`, `transport`, `reduced-order`, `pmi`, `anchor`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-013_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `lambda_q`, `q_par`, `T_e_t_onset`). `-` if none. |
| `value` | string | Frozen public value (ranges and inequalities kept as written, e.g. `<0.5`, `2 to 3`). |
| `unit` | string | Unit as written (`MW/m2`, `GW/m2`, `eV`, `mm`, `MA`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-013_exhaust.csv
The load cascade for Figure 1: the parallel heat flux and the attached target loads against the material limit.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `stage` | number | n/a | Ordinal (1 = parallel flux ... 4 = material limit). |
| `label` | string | n/a | Human-readable stage name. |
| `value` | number | MW/m2 | Heat load in MW/m2 (the parallel flux is given in MW/m2 = 27400 for a common axis). |
| `unit` | string | n/a | `MW/m2`. |
| `note` | string | n/a | Context. |

## data/KFE-013_uedge_scan.csv
The converged UEDGE 8.1.2 upstream-density scan (gate BR-L2-A21). One row per converged steady state.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `n_core_m3` | number | m^-3 | Core density setpoint. |
| `n_e_u_m3` | number | m^-3 | Upstream separatrix electron density. |
| `T_e_u_eV` | number | eV | Upstream separatrix electron temperature. |
| `T_e_t_eV` | number | eV | Target electron temperature. |
| `n_t_over_n_u` | number | - | Divertor/upstream density compression. |
| `state` | string | n/a | `attached`, `marginal (5 eV)`, or `detachment onset`. |

## data/KFE-013_cross_method.csv
The four-method detachment-threshold comparison.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `method` | string | n/a | Two-point model, Lengyel integral, self-written 1-D, or SD1D. |
| `code` | string | n/a | Code / implementation. |
| `q_par_GWm2` | number | GW/m2 | The parallel heat flux at which the method is evaluated. |
| `detachment_requirement` | string | n/a | Seed fraction or dissipation fraction for full detachment. |
| `note` | string | n/a | Context. |

## data/KFE-013_seeding_ladder.csv
The seeding-and-geometry portfolio for Figure 3 (gates BR-L2-A11-SUM, BR-SX-09, BR-L2-A11c).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | number | n/a | Ordinal along the ladder. |
| `geometry` | string | n/a | Divertor configuration. |
| `seed_fraction_pct` | number | % | Representative seed fraction to detach (0 for the seed-free lithium leg). |
| `seed_label` | string | n/a | The value as written (ranges kept, e.g. `2 to 3%`). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## inputs/KFE-013_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `edge`; each anchor carries `value`, `unit`, and `gate`. The DOI field is
the headline v2 DOI.

## figures/KFE-013_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

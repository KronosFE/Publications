# Data dictionary, KFE-016

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline (gate BR-L2-A10).

## data/KFE-016_gates.csv  ·  data/KFE-016_gates.json
The public disruption gate for the breeder. One row.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (`BR-L2-A10`). `BR` = breeder; `L2` = high-fidelity evidence layer. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L2`. |
| `domain` | string | Physics domain (`disruptions`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `estimated` (a reduced-order estimate on a verified equilibrium, not a converged dynamic simulation). |

## data/KFE-016_canonical_anchors.csv
The frozen design-point and disruption anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `tau_CQ`, `E_par`, `f_RE`, `f_h`). |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `7-19`). |
| `unit` | string | Unit as written (`MA`, `MW`, `T`, `m`, `ms`, `eV`, `V/m`, `MJ`, `I_p` for a fraction of plasma current). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to (`BR-L2-A10`). |

## data/KFE-016_cq_tau.csv
The current-quench clock (gate BR-L2-A10). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `T_e_eV` | number | eV | Post-thermal-quench electron temperature. |
| `tau_CQ_ms_Zeff1` | number | ms | Current-quench time tau_CQ = L_p/R_p at effective charge 1. |
| `tau_CQ_ms_Zeff2` | number | ms | Current-quench time at effective charge 2. |
| `tau_CQ_ms_Zeff3` | number | ms | Current-quench time at effective charge 3. |
| `gate` | string | n/a | Gate serial. |

The circuit model is tau_CQ = L_p/R_p with R_p = eta_par (2 R_0)/(kappa a^2) and the parallel Spitzer resistivity
eta_par = 5.2e-5 Z_eff lnLambda / T_e^{3/2}; for the frozen L_p 2.6 uH, R_0 1.20 m, kappa 2.0, a 0.48 m and
lnLambda 15 this collapses to tau_CQ[ms] ~ 0.64 T_e^{3/2} / Z_eff. The frozen 7-19 ms band corresponds to T_e
5-10 eV at Z_eff 1-2.

## data/KFE-016_fields.csv
The runaway field hierarchy (gate BR-L2-A10). Drives the left panel of Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `symbol` | string | n/a | Field symbol (`E_c`, `E_c_eff`, `E_D_preTQ`, `E_par`). |
| `quantity` | string | n/a | Plain-language name. |
| `value` | number | V/m | Field value. |
| `unit` | string | n/a | `V/m`. |
| `note` | string | n/a | Context. |

E_c is the Connor-Hastie critical field (0.31 V/m at n_e 4e20, lnLambda 15); E_c_eff is the Aleynikov-Breizman
radiative effective field (E_c times 1 + Delta_rad, Delta_rad 3-4); E_D_preTQ is the pre-thermal-quench Dreicer
field (~30 E_c at T_e ~ 17 keV); E_par is the induced parallel field (345 V/m at tau_CQ 10 ms). The frozen ratio
is E_par/E_c ~ 1128 and ~280 against E_c_eff.

## data/KFE-016_avalanche.csv
The close-collision avalanche gain (gate BR-L2-A10). Drives the right panel of Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `N_efoldings` | number | - | Number of avalanche e-foldings N = integral dt/tau_a. |
| `gain_e_to_N` | number | - | Multiplication factor e^N. |
| `note` | string | n/a | Context (the frozen band is 20-39 e-foldings; the beam saturates at f_RE I_p ~ 6.8 MA). |

## data/KFE-016_loads.csv
The disruption energy budget and halo-current load (gate BR-L2-A10). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | Energy or load quantity. |
| `value` | string | - | Frozen value. |
| `unit` | string | n/a | `MJ`, `MA`, `MN/m`, or `I_p` for a fraction of plasma current. |
| `note` | string | n/a | Context. |
| `gate` | string | n/a | Gate serial. |

## inputs/KFE-016_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `energy`, `current_quench`, `runaway`, `electromagnetic_loads`,
`parameter_sweep`, `equilibrium_basis`, `mitigation_requirement`, `honest_finding`; each anchor carries `value`,
`unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity value is written with a Unicode minus
in the paper and is intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-016_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file(s) the figure is generated from. |

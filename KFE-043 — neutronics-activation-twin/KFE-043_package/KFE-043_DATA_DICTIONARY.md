# Data dictionary, KFE-043

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline. Neutronic quantities are reported per source neutron and radiological quantities per unit mass
unless a unit says otherwise.

## data/KFE-043_gates.csv  ·  data/KFE-043_gates.json
The public neutronics-and-activation gate roster. One row per gate aspect.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A23`). `BR` = breeder; `L1` reduced-order, `L2` high-fidelity; `A22` the CAD-faithful transport chain, `A23` the activation and rigorous-two-step inventory, `A5` the full-model transport balance, `A12` the design point. The two `BR-L2-A23` rows are the reproduced inventory and its openly carried staged strengthening. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`neutronics`, `activation`, `equilibrium`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-043_transport_chain.csv
The CAD-faithful transport-chain verification (serial BR-L2-A22) and the full-model transport balance (serial
BR-L1-A5).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | Human-readable quantity name. |
| `symbol` | string | n/a | Symbol as written (e.g. `V_ratio`, `T_verif`, `L_full`). |
| `value` | number | varies | Frozen public value. |
| `uncertainty` | number | varies | Monte-Carlo 1-sigma where reported (blank otherwise). |
| `unit` | string | n/a | Unit as written (`per source n`, `MeV/n`, `n/cm2/s`, `MW`; `-` for a dimensionless ratio). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-043_flux_zones.csv
The tallied 175-group VITAMIN-J flux by zone (serial BR-L2-A23). The first wall and the breeder zone.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `zone` | string | n/a | `first wall` or `breeder zone`. |
| `total_flux_n_per_cm2_s` | number | n/cm2/s | Total tallied flux in the zone. |
| `fraction_above_10MeV_pct` | number | % | Fraction of the flux above 10 MeV (first wall only; the 14.1 MeV band). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context, including the inboard attenuation factor. |

## data/KFE-043_activation.csv
The transport-driven ALARA activation after one full-power year, per zone and per cooling time (serial BR-L2-A23).
Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `zone` | string | n/a | `first wall` or `breeder zone`. |
| `cooling_time` | string | n/a | `shutdown`, `1 year` or `100 years`. |
| `cooling_time_years` | number | years | Cooling time as a number (0, 1, 100). |
| `specific_activity_Bq_per_kg` | number | Bq/kg | Specific activity at the cooling time. |
| `decay_heat_W_per_kg` | number | W/kg | Decay heat at the cooling time. |
| `wdr_index` | number | - | 10 CFR 61.55 Class-C waste-disposal-rating index (flat across cooling time). |
| `gate` | string | n/a | Gate serial. |

## data/KFE-043_wdr.csv
The Class-C waste-disposal-rating index by zone against the boundary (serial BR-L2-A23). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `zone` | string | n/a | `first wall`, `breeder zone`, or the `Class-C boundary` reference. |
| `wdr_index` | number | - | The Class-C sum-of-fractions index (first wall 1.5e-5, breeder zone 2.6e-3, boundary 1.0). |
| `boundary` | number | - | The Class-C boundary (1.0). |
| `kind` | enum | n/a | `zone` (a modelled zone) or `boundary` (the index-1 reference line). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-043_nuclides.csv
The dominant-contributor nuclide sequence behind the first-wall decay heat (serial BR-L2-A23).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `nuclide` | string | n/a | Nuclide (e.g. `Mn-56`). |
| `half_life` | number | varies | Half-life value (blank where only a qualitative descriptor is given). |
| `half_life_unit` | string | n/a | Unit of the half-life (`minutes`, `hours`, `days`, `years`, or `long-lived`). |
| `dominant_phase` | enum | n/a | The phase where the nuclide dominates (`shutdown`, `first year`, `century`). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-043_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` (or `burner` for the single distinct-magnet reference row). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `V_ratio`, `phi_fw`, `q_fw_0`, `WDR_bz`, `S_n`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `3.02e19`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `MeV`, `MeV/n`, `n/s`, `n/cm2/s`, `W/kg`, `Bq/kg`, `%`; `-` for a dimensionless ratio). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-043_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `transport_chain`, `full_model_balance`, `tallied_field`, `activation`,
`waste_class`, `twin_acceptance`, `deferred_strengthening`; each anchor carries `value`, `unit`, and `gate`. The DOI
field is the headline v2 DOI. The triangularity value is written with a Unicode minus in the paper and is
intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-043_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from (or `schematic`). |

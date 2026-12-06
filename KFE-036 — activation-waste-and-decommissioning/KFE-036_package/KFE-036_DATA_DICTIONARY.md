# Data dictionary, KFE-036

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-036_gates.csv  ·  data/KFE-036_gates.json
The public activation and waste gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR-L1-A10` = activation inventory and 10 CFR 61 waste classification; `BR-L2-A23` = R2S transport flux / first-wall activation; `ENV-A1` = decommissioning footprint; `ENV-A2` = waste-class clearance timeline; `ENV-A3` = passive safety and stored energy; `ENV-A4` = fuel and resource footprint. |
| `machine` | enum | `breeder` (Hyperion). |
| `layer` | string | Evidence layer: `L1` reduced-order / design-point inventory, `L2` high-fidelity transport-driven R2S. |
| `domain` | string | Result domain (`activation-waste`, `transport-flux`, `footprint`, `waste-routing`, `passive-safety`, `fuel-footprint`). |
| `title` | string | The gate's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-036_activity.csv
The specific-activity and decay-heat trajectories. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `stream` | string | n/a | `FW_2fpy` (EUROFER first wall, two full-power years), `FW_1fpy_R2S` (transport-driven one full-power year), `breeder_2fpy` (ceramic-breeder zone), `breeder_ex_tritium` (breeder zone with bred tritium recovered as product). |
| `quantity` | enum | n/a | `activity` or `decay_heat`. |
| `shutdown`, `1d`, `1yr`, `100yr` | number | Bq/kg or W/kg | Value at that cooling time; blank where not tabulated. |
| `unit` | string | n/a | `Bq/kg` (activity) or `W/kg` (decay heat). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-036_waste_index.csv
The per-component 10 CFR 61.55 sum-of-fractions indices. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `component` | string | n/a | First wall (EUROFER), blanket EUROFER, beryllium multiplier, ceramic breeder. |
| `class_a_index` | number | - | Class-A sum-of-fractions index (boundary 1). For the first wall and breeder this is tritium-dominated while tritium is booked in place. |
| `class_c_index` | number | - | Class-C sum-of-fractions index (boundary 1). Greater-than-Class-C requires an index above 1; no component reaches it. |
| `driver` | string | n/a | The nuclide(s) that set the index (14C for Class C, 3H for Class A). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context, including the ex-tritium values. |

## data/KFE-036_clearance.csv
The waste-class routing timeline for the qualified and reference alloys (gate ENV-A2). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `cooling_time` | string | yr | `1 yr`, `10 yr`, `100 yr`. |
| `kronos_hea_class` | enum | n/a | Waste class of the qualified low-activation high-entropy-alloy structure at that time (`intermediate-level (ILW)`, `low-level (LLW)`, `clearable`). |
| `dirty_reference_class` | enum | n/a | Waste class of a conventional Nb/Mo/Zr-bearing reference alloy on the identical chain (`intermediate-level`). |
| `long_lived_fraction_kronos` | number | - | The share of activity in nuclides with half-life > 100 yr for the qualified structure (0.0 throughout). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context, including the dominant one-year nuclides and the reference-alloy long-lived channels. |

## data/KFE-036_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `S_n`, `phi_FW`, `Q_DT`). `-` if none. |
| `value` | string | Frozen public value (scientific notation and signs kept as written, e.g. `5.628e14`, `-0.30`, `3.02e19`). |
| `unit` | string | Unit as written (`MW`, `MA`, `T`, `m`, `n/s`, `n/cm2/s`, `MeV`, `MW/m2`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-036_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `neutron_field`, `waste_classification`, `waste_routing`, `activity_trajectories`,
`passive_safety`, `stored_energy`, `decommissioning_footprint`, `fuel_footprint`, `materials`; each anchor carries
`value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity value is written with a Unicode
minus in the paper and is intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-036_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

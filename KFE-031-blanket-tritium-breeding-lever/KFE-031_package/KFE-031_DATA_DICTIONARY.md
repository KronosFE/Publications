# Data dictionary, KFE-031

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-031_gates.csv  ·  data/KFE-031_gates.json
The public tritium-breeding / fuel-cycle gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A7`). `BR` = breeder; `L1` reduced-order, `L2` high-fidelity; `A#` an analysis serial; `OUT-#` an export/output-scale re-run; `H-C1` the coverage gate. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`neutronics`, `fuel-cycle`, `equilibrium`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-031_lever.csv
The one-dimensional net TBR by blanket recipe (gate BR-L2-A7 / BR-L2-A7u). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `recipe` | string | n/a | Blanket recipe or the self-sufficiency band endpoints. |
| `order` | integer | n/a | Ordinal position of the recipe along the multiplier-setting lever (blank for band rows). |
| `tbr_1d` | number | - | One-dimensional net tritium breeding ratio (or the band value). |
| `kind` | enum | n/a | `recipe` (a blanket recipe point) or `band` (a self-sufficiency window endpoint). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-031_coverage.csv
The coverage scaling and the honest self-sufficiency crossing (gate H-C1). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `recipe` | string | n/a | Blanket recipe (`literal (Be pack 0.80)`, `solid-Be lever (5 cm)`, `advanced ceiling`). |
| `tbr_1d` | number | - | One-dimensional net TBR of the recipe. |
| `net_at_fcov087` | number | - | Device-integrated net TBR at the nominal coverage fraction f_cov = 0.87 (equals 0.87 times tbr_1d). |
| `fcov_for_tbr105` | number | - | Breeding coverage fraction the recipe needs to reach the 1.05 self-sufficiency value. |
| `eps_max_pct` | number | % | Maximum fuel-cycle processing loss the recipe tolerates, 1 - 1/TBR. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-031_surplus.csv
The per-unit surplus and fuel-cycle regimes (gates BR-L1-A6, BR-L1-A8, BR-OUT-1). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `net_tbr` | number | - | Net tritium breeding ratio at the operating point. |
| `regime` | string | n/a | `consumer`, `threshold`, `defensible ceiling`, `advanced ceiling`, or `register anchor`. |
| `surplus_kgT_fpy` | number | kg-T/fpy | Per-unit surplus S = (TBR - 1) times the burn rate 4.769 kg-T/fpy. |
| `ieq_kg` | number | kg | Equilibrium inventory I_eq = S divided by the tritium decay constant (blank where not applicable). |
| `doubling` | string | n/a | Doubling time to 4 kg from a 2 kg startup inventory, or the depletion time for a consumer. |
| `marker` | string | n/a | `anchor` (a register scenario anchor / operating point marked on the figure). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-031_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` (or `burner` for a distinct-machine reference row). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `TBR_adv`, `f_cov`, `N_burn`, `S_def`, `Lambda_leak`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `7.0e14`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `kg-T/fpy`, `kg`, `kg/yr`, `yr`, `fpy`, `cm`, `vol%`, `%`, `1/s`, `1/cm2/s`, `1/m2/fpy`, `-` for dimensionless, `x` for a factor). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-031_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `breeding_lever`, `neutron_economy`, `coverage_and_selfsufficiency`,
`cross_library`, `fuel_cycle`, `fleet_and_he3`, `materials`; each anchor carries `value`, `unit`, and `gate`. The
DOI field is the headline v2 DOI. The triangularity value is written with a Unicode minus in the paper and is
intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-031_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

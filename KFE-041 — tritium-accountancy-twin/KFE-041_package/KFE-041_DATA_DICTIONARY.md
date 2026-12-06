# Data dictionary, KFE-041

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-041_gates.csv  ·  data/KFE-041_gates.json
The public in-vessel tritium-budget gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A25`). `BR` = breeder; `L1` reduced-order, `L2` high-fidelity; `A#` an analysis serial; `SX`/`CX` fuel-cycle start-up / ceramic serials; `OUT-#` an export/output-scale re-run; `AI` an accountancy-twin module. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `SX`, `CX`, `AI`). |
| `domain` | string | Physics domain (`tritium-transport`, `fuel-cycle`, `activation`, `accountancy`, `equilibrium`, `verification`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a pre-registered twin-closure target or open cross-code item, named openly). |

## data/KFE-041_permeation.csv
The steady permeation flux by case (gate BR-L2-A25). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `temperature_K` | string | K | Wall temperature in kelvin for an isothermal case, or `gradient` for the operating-gradient case (800 to 600 K across the stack). |
| `flux_T_m2_s` | number | T m^-2 s^-1 | Steady permeation flux. Isothermal cases are 6.00e14 (temperature-independent); the operating gradient is 5.16e14. |
| `case` | enum | n/a | `isothermal` or `operating`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context (for example the permeated fraction and re-emission for the operating case). |

## data/KFE-041_inventory.csv
The retained in-wall inventory and breakthrough by temperature (gate BR-L2-A25). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `temperature_K` | string | K | Wall temperature for an isothermal case, or `gradient` for the operating-gradient case. |
| `inventory_T_m2` | number | T m^-2 | Retained in-wall tritium inventory. |
| `inventory_areal` | string | n/a | The same inventory expressed as an areal mass (ug/m^2 or mg/m^2), where published. |
| `breakthrough_s` | string | s | Breakthrough (time-lag) time, where published (192 s at 600 K, 29 s at 800 K). |
| `case` | enum | n/a | `isothermal` or `operating`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-041_ledger.csv
The product-versus-holdup ledger (gates BR-L1-A6, BR-SX-17, BR-CX-17, BR-L2-A25). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `ledger` | enum | n/a | `product` (tritium bred and recovered) or `holdup` (tritium held in the machine). |
| `term` | string | n/a | The ledger line (for example `breeding surplus`, `first-wall permeation`, `retained wall inventory`). |
| `value_grams` | string | g | The term expressed in grams, as a single value or a range (`a to b`); the figure uses the geometric midpoint of a range on the log axis. |
| `label` | string | n/a | The human-readable label as printed on the figure (kg / g / mg as written). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-041_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `J_op`, `R_p`, `I_op`, `N_burn`, `TBR_c`). `-` if none. |
| `value` | string | Frozen public value (ranges, signs and exponents kept as written, e.g. `-0.30`, `5.16e14`, `1.62 to 3.82`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `kg-T/fpy`, `kg`, `g`, `ug/m2`, `mg/m2`, `T/m2/s`, `g-T/m2/fpy`, `g-T/fpy`, `s`, `yr`, `%`, `-` for dimensionless). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-041_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `fuel_cycle_balance`, `permeation`, `inventory`, `product_holdup_ledger`,
`wall_stack`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The
triangularity value is written with a Unicode minus in the paper and is intentionally omitted from `require_present`
to avoid a false ASCII substring miss.

## figures/KFE-041_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

# Data dictionary, KFE-074

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-074_gates.csv  ·  data/KFE-074_gates.json
The public power-interface anchor roster. One row per anchor.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `MV-L1-A1`, `MV-L1-A3`, `BU-L1-A1`, `BU-L1-A10`, `KX-L1-A15`, `KX-L1-A6`). `MV` = MetroVolt interface; `BU` = burner; `KX` = cross-machine; `L1` reduced-order. |
| `machine` | enum | `burner` or `cross` (a cross-machine result). |
| `domain` | string | Physics domain (`power-interface`, `power-balance`, `magnets`, `verification`). |
| `title` | string | The anchor's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the converter-efficiency assumption or the fast direct-current fault-breaking, named openly). |

## data/KFE-074_canonical_anchors.csv
The frozen plant-boundary and interface anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `P_ax`, `phi_i`, `Q_E`, `A`, `eta_DEC`, `P_DEC`, `chi_DC`, `tau_dec`, `tau_p`, `B_plug`). `-` if none. |
| `value` | string | Frozen public value (ranges kept as written, e.g. `2719.7`, `248.75`, `1.318`, `4.14`, `0.49`, `1332.7`, `41.5 / 54.1`). |
| `unit` | string | Unit as written (`MW`, `keV`, `-`, `%`, `kV`, `V`, `ms`, `s`, `T`, `MeV`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-074_dcfrac.csv
The HVDC-native share against converter efficiency (anchor MV-L1-A3). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `eta_DEC` | number | - | Direct-converter efficiency (0.49 to 0.70). |
| `chi_DC_percent` | number | % | HVDC-native share of gross output P_DEC/P_gross (41.5 at 0.49, 54.1 at 0.70). |
| `point` | enum | n/a | `canonical` at 0.49, `register` at 0.70, `half-crossing` near 0.62, else `-`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-074_power_ledger.csv
The charged-end-loss-to-electricity ledger (anchors BU-L1-A10, MV-L1-A3).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `stream` | string | n/a | The power stream (intercepted end-loss, HVDC delivered, unconverted to thermal, neutron to thermal). |
| `power_MW` | number | MW | Power in that stream (2719.7 intercepted, 1332.7 HVDC at 0.49). |
| `path` | enum | n/a | `source`, `hvdc-native`, or `thermal`. |
| `eta_DEC` | number | - | The converter efficiency the row is evaluated at (0.49 or 0.70). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-074_cascade.csv
The conversion cascade from source to the 800 V rack bus (anchor MV-L1-A3). Drives Figure 2 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `path` | enum | n/a | `dc-native` (2 to 3 stages) or `ac` (4 to 5 stages). |
| `stage_index` | number | - | Conversion stage number from the source. |
| `stage_name` | string | n/a | The conversion performed at this stage. |
| `stage_eta` | number | - | Representative per-stage efficiency (0.975 to 0.995). |
| `cumulative_eta_percent` | number | % | Cumulative delivered efficiency to this stage (96.5 final for DC, 93.2 for AC). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-074_amplifier.csv
The gross-to-net amplifier against the engineering gain (anchor MV-L1-A1).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `Q_E` | number | - | Engineering gain (1.10 to 3.00). |
| `amplifier_A` | number | - | A = Q_E/(Q_E - 1) (4.14 at the design point 1.318). |
| `net_loss_pct_for_10pct_dip` | number | % | Net-export loss for a 10 percent plasma dip, A times 10 (41.4 at the design point). |
| `point` | enum | n/a | `design` at Q_E 1.318, else `-`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-074_bus_step.csv
The 800 V bus response to a 40 percent load step (anchor MV-L1-A3). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `t_ms` | number | ms | Time after the load step. |
| `V_bus` | number | V | 800 V rack-bus voltage; peak dip to 793.2 V (6.8 V, 0.85 percent). |
| `in_band` | enum | n/a | `yes` when within the plus/minus 0.5 percent band (796 to 804 V), else `no`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-074_convergence.csv
The timestep refinement for the bus step response (anchor KX-L1-A6). Drives Table 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `dt_us` | number | microsecond | Integration timestep (4.0, 2.0, 1.0, 0.5). |
| `settling_ms` | number | ms | Settling time to the plus/minus 0.5 percent band (2.61, 2.54, 2.51, 2.50). |
| `peak_dip_V` | number | V | Peak voltage excursion (6.71, 6.79, 6.83, 6.84). |
| `GCI_percent` | string | % | Grid-convergence index between successive levels (1.9, 0.6, 0.3; `-` at the coarsest). |
| `gate` | string | n/a | Anchor serial. |

## inputs/KFE-074_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `plant_boundary`, `converter`, `cascade`, `amplifier`, `load_following`, `convergence`, `magnets`,
`reaction`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. Generic
values (the 800 V rack bus, the 50 to 250 kV voltage class, the 40 percent load step) are too generic for a substring
match and are intentionally omitted from `require_present`.

## figures/KFE-074_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

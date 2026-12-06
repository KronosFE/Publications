# Data dictionary, KFE-072

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-072_gates.csv  -  data/KFE-072_gates.json
The public tandem-mirror burner gate roster for the islanded-operation case. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `KX-L1-A9`, `AG-CX-20`, `BR-OUT-4`). `BU` = burner core; `AG` = Aegis housing; `BR` = breeder / fuel-cycle; `MV` = MetroVolt / burner fuel; `KX` = cross-machine; `L1` reduced-order, `L2` higher-fidelity, `SX` cross-cutting serial; `CX` a cross-check serial; `OUT` a fuel-cycle output. |
| `machine` | enum | `burner` or `cross` (a cross-machine / fuel-cycle result). |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `SX`). |
| `domain` | string | Physics domain (`power-balance`, `power-class`, `control`, `black-start`, `fuel-autonomy`, `fuel-cycle`, `neutron-lean`, `fuel-fraction`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the honest fleet-supply gate or the closed-loop demonstration, named openly). |

## data/KFE-072_canonical_anchors.csv
The frozen operating-point and islanded-envelope anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `eta_DEC`, `E_store`, `D_net`, `lambda_T`). |
| `value` | string | Frozen public value (signs, exponents and ranges kept as written, e.g. `1.318`, `104.2`, `18.4`, `170.2`). |
| `unit` | string | Unit as written (`-`, `MW`, `MWe`, `MWh`, `kg`, `kg/day`, `kg/yr`, `kg/fpy`, `g`, `g/yr`, `m3`, `T`, `MeV`, `s`, `yr`, `1/yr`, `%`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-072_scaling.csv
The near-linear net-output scaling with central-cell length (gate KX-L1-A9). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `housing` | string | n/a | Power class at that length (forward-base / directed-energy, reference / data-centre, utility). |
| `length_m` | number | m | Central-cell length (55, 440, 1400). |
| `P_net_MWe` | number | MWe | Net electric output (104.2, 850.0, 2831.9). |
| `q_wall_MW_m2` | number | MW/m2 | First-wall heat load, fixed at 1.17 across the range. |
| `Q_E` | number | - | Engineering gain at the fixed operating point (1.318). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-072_loadfollow.csv
The islanded load-following envelope parameters (gate AG-CX-20).

| Column | Type | Description |
|--------|------|-------------|
| `quantity` | string | The envelope quantity (load-following depth, DEC trim time constant, plasma lag, buffer rating, buffer energy, bridge energy). |
| `symbol` | string | Symbol as written. |
| `value` | string | Frozen value (0 to 104, ~1, 8, 246, 1.1, 0.23). |
| `unit` | string | Unit (MWe, ms, s, MWh). |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## data/KFE-072_blackstart.csv
The black-start energy audit (gate AG-SX-01). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `label` | string | n/a | The audited quantity (delivered start energy, earlier reference, required electrical store). |
| `energy_MWh` | number | MWh | Energy (8.0 delivered, 7.4 earlier reference, 18.4 store). |
| `kind` | enum | n/a | `delivered`, `earlier`, `store`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context; the store is the delivered energy divided by the wall-plug efficiency 0.435. |

## data/KFE-072_fuel.csv
The one-year fuel-autonomy package (gates AG-L1-A8, AG-CX-17, AG-L1-A6).

| Column | Type | Description |
|--------|------|-------------|
| `component` | string | The package component or binding quantity. |
| `value` | string | Frozen value (21.3, 30, ~1, 0.5, 18, 0.3, 0.8). |
| `unit` | string | Unit (kg, t, kg/day, %, g, m3). |
| `kind` | enum | `reactive`, `package`, `binding`, `minor`. |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## data/KFE-072_symbiosis.csv
The breeder-burner helium-3 and tritium flows (gates BR-OUT-2, BR-CX-16, MV-CX-29, BR-OUT-4). Drives Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `flow` | string | n/a | The flow (breeder banked He-3, breeder in-plasma co-production, burner self-bred tritium, burner net He-3 demand, US domestic He-3 flow). |
| `value_kg_yr` | number | kg/yr (or kg/fpy) | Numeric value on a common per-year axis (0.9, 0.154, 32, 170.2, 1.5). |
| `display` | string | n/a | The value as written (0.9 kg/yr, 154 g/yr, 32 kg/fpy, 170.2 kg/fpy, 1 to 2 kg/yr). |
| `side` | enum | n/a | `breeder`, `burner`, or `context`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-072_burnlean.csv
The burn-lean neutron trade (gate AG-CX-16). Drives Figure 5.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `mode` | enum | n/a | `standard` or `burn-lean`. |
| `P_n_MW` | number | MW | Neutron power (234 standard, 93.5 burn-lean). |
| `label` | string | n/a | Mode label. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context; 60.0 percent removed for a ~4 percent fusion-power cost. |

## data/KFE-072_fleet.csv
The fleet-closure requirement (gate BR-OUT-4). Drives Figure 6.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `TBR` | number | - | Breeder net tritium-breeding ratio (1.186, 1.34, 1.80). |
| `S_br_kg_yr` | number | kg/yr | Per-breeder annual helium-3 banking rate (0.89, 1.62, 3.82). |
| `n_breeders_per_burner` | number | - | Breeders required per burner to meet the 170.2 kg/fpy net demand (191, 105, 45). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## inputs/KFE-072_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `operating_point`, `net_output_scaling`, `islanded_loadfollowing`, `black_start`, `fuel_autonomy`,
`helium3_symbiosis`, `burn_lean`, `fleet_closure`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI
field is the headline v2 DOI. Generic values (for example the plug density ratio 16) are intentionally omitted from
`require_present`.

## figures/KFE-072_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

# Data dictionary, KFE-024

Field definitions for every data file in this package. All values are public-canon anchors, each design
targets, model outputs, or inferences from public REBCO-irradiation literature; none is a measurement.

## data/KFE-024_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `domain` | enum | `host` · `selection` · `tension` · `stabilizer` · `interlayer` · `quench` · `open`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Phi*_un`, `T_MIT`, `v_nz`, `E_cell`). `-` if none. |
| `value` | string | Frozen public value (ladders kept as written). |
| `unit` | string | Unit as written. `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. `register` for the shield-set budget. |

## data/KFE-024_verification.csv
The public gate validators this paper cites (physics-and-engineering set). One row per gate.
| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-SX-04`). |
| `machine` | enum | `breeder` · `shared`. |
| `domain` | string | `materials` · `damage` · `sensing`. |
| `title` | string | The gate's question, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) · `deferred` (the open item). |
| `validator_url` | string | The live-recompute card for the gate. |

## data/KFE-024_selection.csv  (Figure 1)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `tape` | enum | , | `un-doped` · `APC` · `budget`. |
| `A_gain` | number | , | Maximum fractional pinning gain available from irradiation. |
| `Phi_r_e22` | number | 1e22 n/m2 | Pinning-saturation fluence. |
| `break_even_e22` | number | 1e22 n/m2 | Frozen break-even fluence (the authoritative anchor; the damage scale is calibrated to it). |
| `color` | string | , | Plot colour key. |
| `note` | string | , | What the row is. |

The two-population model is Jc/Jc0 = [1 + A(1 - exp(-Phi/Phi_r))] * [1 - (Phi/Phi_g)^2]; the damage scale
Phi_g is solved from the stored break-even so the curve returns to 1.0 there. Only the break-even fluences and
the budget are frozen anchors.

## data/KFE-024_sublattice.csv  (Figure 2)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `sublattice` | enum | , | `oxygen` · `copper` · `barium` · `yttrium`. |
| `share_pct` | number | % | Share of atomic displacements. Only the oxygen share (about 78) is the frozen anchor; the metal shares are apportioned by displacement threshold and site multiplicity. |
| `note` | string | , | Source of the share. |

## data/KFE-024_stabilizer.csv  (Figure 3)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `conductor` | enum | , | `copper` · `graphene-aluminium`. |
| `model` | string | , | `non-saturating` (copper) or `saturating` (aluminium). |
| `k_cu_perT` | number | 1/T | Copper linear magnetoresistance coefficient (non-saturating Kohler). |
| `f_sat` | number | , | Aluminium saturating-magnetoresistance amplitude. |
| `B_sat_T` | number | T | Aluminium saturation field scale. |
| `note` | string | , | Context (Reg.#29: saturating graphene-aluminium bypass across 30-35 T). |

## data/KFE-024_v2o3.csv  (Figures 4 and 5)
Two blocks. Block 1, the Mott transition: `param` / `value` / `unit` / `note` with `T_MIT` (160 K), `width_w`,
`rho_metal`, `rho_insulator`, `operating_point` (20 K). Block 2, the protection trade: `option` / `eta` /
`charge_days` / `note` for no-insulation, partial-insulation and the V2O3 Mott interlayer. The resistivity model
is rho(T) = rho_m + (rho_i - rho_m) / (1 + exp[(T - T_MIT)/w]).

## inputs/KFE-024_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `host_design_point`, `selection_rule`, `operating_point_tension`, `stabilizer`,
`self_protecting_interlayer`, `quench_budget`, `open_item`; each anchor carries `value`, `unit` and `gate`.

## figures/KFE-024_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

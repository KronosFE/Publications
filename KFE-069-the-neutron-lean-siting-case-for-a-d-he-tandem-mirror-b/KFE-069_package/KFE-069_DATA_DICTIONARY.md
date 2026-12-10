# Data dictionary, KFE-069

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-069_gates.csv  ·  data/KFE-069_gates.json
The public neutron-lean siting-gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BV-07`, `KX-L1-A3-BU`, `AG-CX-16`, `MV-CX-28`, `MV-CX-29`). `BV` = burner neutronics / budget; `MV` = MetroVolt-class siting; `AG` = Aegis-class housing; `KX` = cross-machine; `M` = machine power; `L1` reduced-order, `L2` higher-fidelity cross-check, `CX` cross-cutting serial. A suffix (e.g. `KX-L1-A3-BU`) marks a machine slice. |
| `machine` | enum | `burner` (every gate in this record is a burner gate). |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `CX`). |
| `domain` | string | Physics domain (`neutron-budget`, `transport`, `burn-lean`, `siting-dose`, `tritium`, `power-balance`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the open confirming checkpoint, named openly). |

## data/KFE-069_canonical_anchors.csv
The frozen operating-point, budget, burn-lean, shield and tritium anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `P_fus`, `P_n`, `f_n`, `Gamma_n`, `f_burn`, `t_lean`, `I_mob`). `-` if none. |
| `value` | string | Frozen public value (signs, exponents and ranges kept as written, e.g. `1.318`, `233.95`, `0.098`, `0.263`, `2.80`, `3.6`). |
| `unit` | string | Unit as written (`-`, `MW`, `MWe`, `keV`, `MeV`, `T`, `%`, `m2`, `MW/m2`, `m concrete`, `uSv/h`, `g`, `kg/fpy`, `:1`, `1/s`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-069_budget.csv
The neutron budget by energy line (gate BV-07). Drives Figure 1 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `line` | string | n/a | `hard (D-T self-burn)`, `soft (D-D)`, or `total`. |
| `source` | string | n/a | The reaction producing the line. |
| `neutron_energy_MeV` | number | MeV | Neutron energy (14.03 hard, 2.45 soft). |
| `power_MW` | number | MW | Neutron power carried by the line (140.4 hard, 93.5 soft, 233.95 total). |
| `power_share_pct` | number | % | Share of the total neutron power (60 hard, 40 soft). |
| `count_share_pct` | number | % | Share of the total neutron count (21 hard, 79 soft). |
| `gate` | string | n/a | Gate serial. |

## data/KFE-069_masterlaw.csv
The master law P_n = 93.5 [1 + 5.73 f_burn] (gates BV-07, AG-CX-16). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `f_burn` | number | - | In-situ triton burnup fraction (0.00 to 0.30). |
| `P_n_MW` | number | MW | Total neutron power at that burnup fraction. |
| `point` | enum | n/a | `floor` (the 93.5 MW D-D floor at f_burn 0), `design` (the 233.95 MW reference at f_burn 0.263), `burn-lean`, or `-`. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-069_shield.csv
The point-kernel public dose versus concrete thickness (gate MV-CX-28). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `thickness_m` | number | m | Concrete shield thickness. |
| `dose_lean_uSv_h` | number | uSv/h | Public dose rate at 50 m for the neutron-lean burner; crosses the 0.11 target at 2.80 m. |
| `dose_DT_uSv_h` | number | uSv/h | Public dose rate at 50 m for a same-power D-T source (14.7x stronger); crosses the 0.11 target at 3.06 m. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-069_tritium.csv
The mobile tritium source term (gate MV-CX-29). Drives Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `configuration` | string | n/a | `Kronos neutron-lean burner` or `D-T-class plant`. |
| `mobile_inventory_g` | number | g | Mobile (releasable) tritium inventory (3.6 g for the burner, about 1000 g for a D-T plant); the ratio is about 275x. |
| `basis` | string | n/a | The model basis for the value. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-069_fuelscan.csv
The neutron-fraction and wall-loading benchmarks against D-T classes (gate BV-07).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `class` | string | n/a | The benchmark class (`ideal neutron-free limit`, `Kronos neutron-lean burner`, `ITER-class D-T first wall`, `ARC-class D-T pilot`). |
| `neutron_fraction_pct` | number | % | Neutron power fraction (0 ideal, 5.44 Kronos, 80 D-T). |
| `wall_loading_MW_m2` | number | MW/m2 | First-wall neutron loading (0.098 Kronos, 0.65 ITER-class, 2.5 ARC-class). |
| `note` | string | n/a | Context. |
| `gate` | string | n/a | Gate serial. |

## inputs/KFE-069_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `reference_operating_point`, `neutron_budget`, `burn_lean_lever`, `reactions`, `siting`,
`tritium_source_term`, `benchmarks`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the
headline v2 DOI. The triton burnup fraction 0.26 and the plug density ratio are too generic for a substring match and
are carried in context rather than in `require_present`.

## figures/KFE-069_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

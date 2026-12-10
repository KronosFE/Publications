# Data dictionary, KFE-075

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline, or representative curves that pass through those anchors (noted per file).

## data/KFE-075_gates.csv  ·  data/KFE-075_gates.json
The public power-delivery anchor roster. One row per anchor.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `MV-CX-04`, `MV-CX-10`, `MV-CX-05`, `MV-CX-25`, `BU-CX-01`, `KX-L1-A15`). `MV-CX` = MetroVolt cross-cutting power-delivery; `BU` = burner; `KX` = cross-machine. |
| `machine` | enum | `burner` or `cross`. |
| `domain` | string | Physics domain (`power-delivery`, `operating-point`, `magnets`). |
| `title` | string | The anchor's decision / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an open item carried openly). |

## data/KFE-075_canonical_anchors.csv
The frozen operating-point and four-decision anchors.

| Column | Type | Description |
|--------|------|-------------|
| `decision` | string | Which of the four decisions the anchor belongs to (`(i)`..`(iv)`), or `(carried)` for the operating point. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `f_dir`, `eta_DEC`, `f_star`, `eta_DAB`, `f_follow`, `I_pk`, `m_crit`). `-` if none. |
| `value` | string | Frozen public value (ranges kept as written). |
| `unit` | string | Unit as written. |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-075_dab.csv
The dual-active-bridge efficiency against switching frequency (anchor MV-CX-04). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `f_kHz` | number | kHz | Switching frequency (0.4 to 200 kHz, log-spaced), plus the exact optimum. |
| `eta_DAB_percent` | number | % | DAB efficiency, 1 minus (conduction + switching + magnetic loss); 98.85 at the optimum. |
| `point` | enum | n/a | `optimum` at f-star 15.81 kHz, else `-`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-075_cascade.csv
The two source-to-chip conversion cascades (anchor MV-CX-04). Drives Figure 2 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `path` | enum | n/a | `dec-direct` (3 stages) or `sst-fed` (4 stages). |
| `stage_index` | number | - | Conversion stage number from the source. |
| `stage_name` | string | n/a | The conversion performed at this stage. |
| `stage_eta` | number | - | Per-stage efficiency. |
| `cumulative_eta_percent` | number | % | Cumulative delivered efficiency to this stage (88.39 final for DEC-direct, 85.43 for SST-fed). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-075_swing.csv
The island frequency against time (anchor MV-CX-10). Drives Figure 3. The trajectory is a representative single-dip
response whose minima are the exact frozen nadirs; the frozen anchors are the nadirs and the gain, not the curve shape.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `t_s` | number | s | Time; the generation-loss step is applied at 0.2 s. |
| `freq_following_Hz` | number | Hz | Grid-following island frequency; nadir 49.373 Hz (below the 49.5 Hz load-shed line). |
| `freq_forming_Hz` | number | Hz | Grid-forming island frequency; nadir 49.900 Hz (clear of load-shed). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-075_convergence.csv
The step-refinement of the grid-forming nadir (anchor MV-CX-10). Drives Table 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `dt_ms` | number | ms | Forward-Euler time step (2.0, 1.0, 0.5, 0.25, 0.10). |
| `nadir_following_Hz` | number | Hz | Grid-following nadir (49.37304 to 49.37292). |
| `nadir_forming_Hz` | number | Hz | Grid-forming nadir (49.90009 to 49.90005). |
| `gain_Hz` | number | Hz | Nadir gain (0.52705 to 0.52713); stable to sub-milli-hertz. |

## data/KFE-075_fault.csv
The undamped LC-discharge fault current against time (anchor MV-CX-05). Drives Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `t_us` | number | microsecond | Time after the bolted short, to 1.25 times the peak time. |
| `current_kA` | number | kA | Quarter-sine fault current; resonant peak 316.2 kA at 248 microseconds. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-075_i2t.csv
The let-through current and action integral against clearing time (anchor MV-CX-05).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `t_c_us` | number | microsecond | Solid-state-circuit-breaker clearing time. |
| `let_through_kA` | number | kA | Interrupted current on the inductance-limited ramp (4.0 kA at 2 microseconds). |
| `I2t_A2s` | number | A^2 s | Let-through action integral (10.666 at 2 microseconds); grows as the cube of the clearing time. |
| `point` | enum | n/a | `design` at the 2 microsecond clearing time, else `-`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-075_sourcefault.csv
The converter-versus-grid prospective fault comparison (anchor MV-CX-05).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `source` | string | n/a | The fault-current source (DEC collector, grid tie, or their ratio). |
| `fault_current_kA` | string | kA | Prospective fault current (3 converter, 50 grid, 17 ratio). |
| `basis` | string | n/a | How the value arises. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-075_energy.csv
The ride-through stored energy and battery mass for the three bridge cases (anchor MV-CX-25). Drives Figure 5.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `case` | string | n/a | `full-IT`, `critical set`, or `black-start aux`. |
| `power_MW` | number | MW | Load held (30, 6, 5). |
| `bridge_s` | number | s | Bridge time (300, 300, 480). |
| `energy_MJ` | number | MJ | Stored energy E = Pt (9000, 1800, 2400). |
| `mass_t` | number | t | Lithium-ion mass at 200 Wh/kg (12.5, 2.5, 3.3). |
| `status` | enum | n/a | `carried` or `not carried` (the full-IT store is not carried, by choice). |
| `gate` | string | n/a | Anchor serial. |

## inputs/KFE-075_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `operating_point`, `decision_i_sst`, `decision_ii_gridforming`, `decision_iii_fault`,
`decision_iv_ridethrough`, `codes`, `deferred_items`; each anchor carries `value`, `unit` and `gate`. The DOI field is
the headline v2 DOI. Generic values (the 800 V rack bus, the 50 kA grid fault, the 40 percent class figures) are too
generic for a substring match and are intentionally omitted from `require_present`.

## figures/KFE-075_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

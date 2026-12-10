# Data dictionary, KFE-092

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the frozen
baseline.

## data/KFE-092_gates.csv  ·  data/KFE-092_gates.json
The public consumable-centrepost prognostics gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR-L1-A13b` = fluence-shield-life and resolved design life; `BR-SX-04` = conductor break-even fluence; `BR-SX-12` = 3-D fluence and dpa scan; `BR-SX-13` = structural FEA (non-binding); `QS-10` = winding strain (non-binding); `BR-SX-16` = lifetime synthesis and mid-current recovery; `BR-SX-18` = swap cadence and availability; `KX-L1-A21` = admissible current window; `KX-L1-A15` = in-winding observable; `SH-040`/`SH-073`/`SH-043` = out-of-distribution detector, conformal coverage and dropout-robust estimate; `KFE-CF-BR-107`/`KFE-CF-BR-019` = cartridge condition feature and duty scheduler; `BR-SX-14`/`BR-SXD-06` = the two honest open items. |
| `domain` | string | Result domain (`fluence-shield-life`, `conductor-break-even`, `3-D-fluence-dpa`, `structural-fea`, `winding-strain`, `lifetime-synthesis`, `swap-cadence-availability`, `current-window`, `in-winding-observable`, `ood-regime-detector`, `conformal-coverage`, `dropout-robust`, `cartridge-condition-feature`, `duty-scheduler`, `observable-neutron-tolerance`, `radial-budget`). |
| `role` | string | The element's role in the architecture (`calibration`, `physics channel`, `data channel`, `backstop`, `scheduling`, `non-binding guard`, `recovery lever`, `honest open item`). |
| `status` | enum | `frozen anchor` (a measured de-risking gate), `target` (a pre-registered bar for the real-time layer), or `open item` (a named open item carried openly). |
| `title` | string | The gate's result, in plain language. |
| `machine`/`layer` | string | (JSON only) `breeder`; evidence layer `L1`/`SX`/`SXD`/`SH`/`CF`. |

## data/KFE-092_fluence_shield_life.csv
The fluence-shield-life map that calibrates the physics channel. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `shield_cm` | number | cm | Inboard tungsten-carbide shield thickness. |
| `fluence_rate_per_m2_fpy` | number | m^-2 fpy^-1 | Fast-neutron fluence rate (E > 0.1 MeV) at the centrepost conductor; blank where not separately reported. |
| `life_fpy` | number | fpy | Resolved centrepost service life at that shield. |
| `ci_low`, `ci_high` | number | fpy | Transport confidence interval where reported (30 cm). |
| `is_anchor` | enum | n/a | `yes` for a frozen transport anchor. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-092_life_bases.csv
The family of defensible centrepost-life estimates across modelling bases. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `basis` | string | n/a | The modelling basis (bare midplane, raw worst-case disk, 3-D design scan, lifetime synthesis, 30/40/45 cm WC shield, idealised). |
| `life_fpy` | number | fpy | The life estimate for that basis. |
| `serial` | string | n/a | Gate serial or `register`. |
| `class` | enum | n/a | `inadmissible`, `intermediate`, `resolved`, or `idealised` (sets the bar colour). |
| `note` | string | n/a | Context. |

## data/KFE-092_current_window.csv
The admissible plasma-current window and the damage-life trade. Drives Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `q95` | number | - | Edge safety factor at that current. |
| `I_p_MA` | number | MA | Plasma current. |
| `dpa_per_fpy` | number | dpa/fpy | Wall displacement-damage rate at that current. |
| `life_fpy` | number | fpy | Centrepost life at that current (blank where not separately reported). |
| `P_fus_MW` | number | MW | Fusion power at that current (blank where not separately reported). |
| `in_window` | enum | n/a | `yes` if inside the admissible window 8.779 to 9.656 MA. |
| `gate` | string | n/a | Gate serial. |
| `label` | string | n/a | Operating-point description. |

## data/KFE-092_conductor_breakeven.csv
The measured REBCO break-even fast fluence that fixes the Miner end-of-life criterion.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `tape` | string | n/a | REBCO tape type (`un-doped (recommended)`, `APC-pinned`). |
| `breakeven_fluence_per_m2` | number | m^-2 | Fast fluence at which the normalised critical current meets its end-of-life criterion. |
| `serial` | string | n/a | Gate serial (BR-SX-04). |
| `note` | string | n/a | Context, including the 1.48x budget of the un-doped rule. |

## data/KFE-092_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `quantity` | string | Human-readable quantity name. |
| `value` | string | Frozen public value (scientific notation and signs kept as written, e.g. `0.58 fpy`, `1.7e23 m^-2 fpy^-1`, `5.64e22 m^-2`, `18.85 dpa fpy^-1`, `-0.30`). |
| `gate` | string | Gate serial the value resolves to. |
| `note` | string | Context. |

## inputs/KFE-092_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the paper
(ASCII-safe substrings, so entity-encoded symbols are matched against the literal HTML text). The `doi` field is the headline v2
DOI used by the manifest. Grouped `design_point`, `centrepost_life`, `fluence_shield_life`, `life_bases`, `conductor_breakeven`,
`current_window`, `scheduling`, `structural_quench_nonbinding`, `estimator`, `honest_open_items`.

## figures/KFE-092_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from (Figure 3 is a deterministic synthetic trace generated in the figure script). |

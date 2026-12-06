# Data dictionary, KFE-021

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-021_gates.csv  ·  data/KFE-021_gates.json
The public operating-window gate roster for the density-axis study. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L1-A2`). `BR` = breeder; `KX` = KODEX / reduced-order; `HX` = cross-check / edge-code verification; `-FF` suffix = owed full-flux edge solve. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order · `L2` high-fidelity. |
| `domain` | string | Physics domain (`operating-window`, `edge-transport`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-021_density_axis.csv
The three marks on the Greenwald-fraction axis. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `point` | string | n/a | `operating`, `detachment`, or `limit`. |
| `f_G` | number | - | Greenwald fraction n_e_bar / n_GW at that mark (0.35, 0.6, 1.0). |
| `label` | string | n/a | Human-readable label. |
| `note` | string | n/a | Context. |

## data/KFE-021_gain_window.csv
The nine-point corner-grid fusion-gain window and the enclosed design point (gate KX-L1-A1 / BR-L1-A2). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `point` | string | n/a | `window_low`, `design`, or `window_high`. |
| `Q` | number | - | Fusion gain at that point (2.735, 3.076, 3.460). |
| `P_fus_MW` | number | MW | Fusion power at that point (58.6, 85.04, 118.9). |
| `label` | string | n/a | Human-readable label. |
| `note` | string | n/a | Context. |

## data/KFE-021_edge_scan.csv
The UEDGE one-dimensional scrape-off-layer target-temperature collapse (gate BR-L2-A21). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `f_G` | number | - | Upstream Greenwald fraction. |
| `T_e_t_eV` | number | eV | Divertor target electron temperature (14.4 attached, 5.28 marginal, 1.05 detached). |
| `state` | string | n/a | `attached`, `marginal` (at the 5 eV detachment threshold), or `detached`. |
| `note` | string | n/a | Context, including the divertor/upstream density ratio at onset (n_t/n_u 31). |

## data/KFE-021_mission_points.csv
Representative operating points from the mission-point scan (gate BR-L1-A2); the source strength and wall loading are a strict one-to-one invariant.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `point` | string | n/a | `design point`, `low-T neighbour`, or `hot-dense peak`. |
| `f_G` | number | - | Greenwald fraction. |
| `T_i0_keV` | string | keV | On-axis ion temperature (`-` for the design point, carried as the anchor). |
| `S_n_1e19` | number | 1e19 /s | Neutron source strength. |
| `S_n_factor` | number | x | Source strength relative to the design point (1.000, 0.967, 1.790). |
| `Gamma_wall_MW_m2` | number | MW/m^2 | First-wall neutron loading. |
| `Q` | string | - | Fusion gain (`-` where the point is off the duty band). |
| `duty` | string | n/a | `on-duty` or `off-duty` (tritium over-breeding duty band). |

## data/KFE-021_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `n_GW`, `f_G`, `Q`, `S_n`, `Gamma_wall`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `1.33e21`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `1/s`, `MW/m^2`, `eV`, `%`, `x` for a factor, `n_GW` for a Greenwald-fraction multiple). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-021_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `greenwald`, `power_balance`, `gain_window`, `mission_points`,
`edge_detachment`, `walls`, `deferred_strengthening`, `burner_contrast`; each anchor carries `value`, `unit`, and
`gate`. The DOI field is the headline v2 DOI. The triangularity value is written with a Unicode minus in the paper
and is intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-021_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

# Data dictionary, KFE-011

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-011_gates.csv  ·  data/KFE-011_gates.json
The public turbulence gate roster for the confinement study. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A1c`). `BR` = breeder; `REG` = register cross-reference; `HX` = cross-check; `CX` = limit/extension case. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order · `L2` high-fidelity · `REG` register cross-reference. |
| `domain` | string | Physics domain (`turbulence`, `transport`, `reduced-order`, `anchor`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-011_nt_suppression.csv
Cross-method synthesis: the negative-triangularity suppression from four independent calculations plus the
collisionality and finite-beta robustness rows. Drives Figure 1 and the Figure 2 endpoints.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `channel` | string | n/a | Transport channel / robustness test. |
| `code` | string | n/a | Code that produced the number (CGYRO / TGLF). |
| `method` | string | n/a | `nonlinear`, `linear`, `quasilinear`, or `electromagnetic`. |
| `suppression_low` | number | % | Low end of the suppression band vs the positive-triangularity twin. |
| `suppression_high` | number | % | High end of the band. |
| `headline` | number | % | The headline value carried by the design. |
| `conditions` | string | n/a | The conditions that make the result hold (mass ratio, gradient, scan). |

## data/KFE-011_etg_flux.csv
Electron-scale (ETG) nonlinear heat flux, negative versus positive triangularity (gate REG-P13, mu = 400).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `aLTe` | number | - | Normalised electron-temperature gradient a/L_Te. |
| `Q_e_NT` | number | Q_GB | Electron heat flux (negative triangularity), gyro-Bohm units. |
| `Q_e_PT` | number | Q_GB | Electron heat flux (positive triangularity); blank where the NT case is quiet. |
| `suppression_pct` | number | % | Suppression S = 1 - Q_NT/Q_PT. |
| `note` | string | n/a | Context. |

## data/KFE-011_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `delta`, `Q_i_NT`, `gamma`). `-` if none. |
| `value` | string | Frozen public value (ranges kept as written, e.g. `79-80`, `56-66`). |
| `unit` | string | Unit as written (`Q_GB` = gyro-Bohm, `c_s/a` = sound speed over minor radius). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-011_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `turbulence`; each anchor carries `value`, `unit`, and `gate`. The DOI
field is the headline v2 DOI.

## figures/KFE-011_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

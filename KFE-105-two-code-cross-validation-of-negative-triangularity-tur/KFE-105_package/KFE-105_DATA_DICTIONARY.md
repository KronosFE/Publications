# Data dictionary, KFE-105

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the frozen
baseline.

## data/KFE-105_gates.csv  ·  data/KFE-105_gates.json
The public two-code cross-validation gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR-L2-A1c` = nonlinear ion-scale suppression at real mass; `REG-P13` = nonlinear ETG electron-scale suppression; `BR-L2-A18` = standalone linear reference; `BR-L2-A18b` = byte-exact reg01 benchmark; `BR-L2-A18c` = cross-scale linear spectrum; `BR-L2-A17` = TGLF/TGYRO flux-matched transport on config-22021; `BR-L1-A11` = confinement anchor H98 and the residual-0.61 limit-cycle wrinkle; `BR-L2-A13` = collisionality robustness; `BR-L2-A5` = finite-beta apex; `BR-L2-A3` = Dimits transport stiffness; `BR-L2-A1e` = kinetic-electron critical gradient; `KX-L1-A6` = verification-and-validation suite; `BR-L2-A18d` and `REG-P13-MS` = the two named confirming calculations (deferred). |
| `machine` | enum | `breeder` (Hyperion). |
| `layer` | string | Evidence layer: `L1` design-point, `L2` high-fidelity transport-driven analysis. |
| `domain` | string | Result domain (`nonlinear-ion-scale`, `nonlinear-etg`, `linear-reference`, `byte-exact`, `linear-spectrum`, `quasilinear-transport`, `confinement-anchor`, `collisionality-robustness`, `finite-beta`, `transport-stiffness`, `critical-gradient`, `verification-suite`, and the two deferred domains). |
| `title` | string | The gate's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-105_flux.csv
The CGYRO nonlinear saturated heat fluxes at negative and positive triangularity, for the ion scale and the electron (ETG) scale.
Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `scale` | enum | n/a | `ion` (ion-scale turbulence at real mass) or `ETG` (electron-temperature-gradient scale). |
| `triangularity` | enum | n/a | `NT` (negative triangularity, delta = -0.30, the design branch) or `PT` (positive-triangularity comparator, delta = +0.30). |
| `Q_gyrobohm` | number | gyro-Bohm | The saturated heat flux in gyro-Bohm units. |
| `mass_ratio` | number | - | The electron-to-ion mass ratio used (3672 at ion scale, 400 at electron scale). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-105_etg_ladder.csv
The electron-scale (ETG) heat flux versus the electron temperature gradient, at negative and positive triangularity. Drives
Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `aLTe` | number | - | Normalized inverse electron temperature gradient scale length a/L_Te. |
| `Qe_NT` | number | gyro-Bohm | ETG heat flux at negative triangularity. |
| `Qe_PT` | number | gyro-Bohm | ETG heat flux at positive triangularity. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-105_dimits.csv
The transport-stiffness (Dimits) curve: the ion gyro-Bohm heat flux versus the ion temperature gradient at negative triangularity.
Illustrative reconstruction pinned to the frozen anchors (knee at a/L_T = 2.0 to 2.3, stiffness factor about 430, operating point
at a/L_T = 1.30). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `aLT` | number | - | Normalized inverse ion temperature gradient scale length a/L_T. |
| `Qi_gyrobohm` | number | gyro-Bohm | Ion heat flux (log axis). |
| `regime` | enum | n/a | `sub-Dimits` (quiet basin), `approach`, `knee`, or `stiff` (above the knee). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context, including the operating point and the knee. |

## data/KFE-105_xval_summary.csv
The cross-validation summary: the negative-versus-positive-triangularity suppression for each independent measure. Drives
Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `measure` | string | n/a | The independent measure (ion-scale flux, ETG flux, linear spectrum, collisionality scan, quasilinear confinement). |
| `code_mode` | string | n/a | The code and mode that produced it. |
| `quantity` | string | n/a | The quantity compared. |
| `NT_vs_PT` | string | n/a | The negative-versus-positive-triangularity values or condition. |
| `suppression_low` | number | % | Lower bound of the reported suppression range. |
| `suppression_high` | number | % | Upper bound of the reported suppression range. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-105_spectrum.csv
The cross-scale CGYRO linear growth-rate spectrum at negative and positive triangularity. Reference data for the 31 to 60 percent
spectrum-wide suppression.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `ky` | number | - | Binormal wavenumber k_y (resolved window 0.1 to 6.0). |
| `gamma_NT` | number | a-units | Linear growth rate at negative triangularity. |
| `gamma_PT` | number | a-units | Linear growth rate at positive triangularity. |
| `suppression_pct` | number | % | Suppression at that wavenumber. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-105_robustness.csv
The collisionality scan and the finite-beta points. Reference data for the robustness statement.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `axis` | enum | n/a | `collisionality` or `beta`. |
| `point` | string | n/a | The scan point label. |
| `value` | number | - | The scan value (nu-star multiplier, or beta_e). |
| `unit` | string | n/a | `x` (collisionality multiplier) or `-` (beta_e). |
| `advantage_or_state` | string | n/a | The transport advantage in percent (collisionality) or the basin state (beta). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-105_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_NT`, `Qe_PT`, `tau_E`, `gamma`, `aLT_op`). `-` if none. |
| `value` | string | Frozen public value (scientific notation, ranges and signs kept as written, e.g. `37.2`, `0.3179`, `-0.2384`, `2.0-2.3`, `-0.30`). |
| `unit` | string | Unit as written (`MW`, `MA`, `T`, `m`, `gyro-Bohm`, `s`, `a-units`, `%`, `x`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-105_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the paper.
Grouped `design_point`, `cgyro_ion_scale`, `cgyro_etg`, `cgyro_linear`, `tglf_tgyro`, `robustness`, `dimits`, `acceptance`, `vv`;
each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity value is written with a
Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-105_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

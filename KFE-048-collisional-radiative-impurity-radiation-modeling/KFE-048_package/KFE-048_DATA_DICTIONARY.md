# Data dictionary, KFE-048

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-048_gates.csv  ·  data/KFE-048_gates.json
The public radiated-power gate roster. One row per step / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A29`, `KX-L1-A3`). `BR` = breeder; `KX` = radiation-transport cross-check; `-` marks the owed next step, which has no frozen serial. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order / anchor; `L2` high-fidelity or integrated solve. |
| `domain` | string | Physics domain (`reduced-order`, `anchor`, `equilibrium`, `atomic-radiation`, `radiation-transport`, `verification`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-048_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `L_z_W`, `Z_eff`, `S_W`). `-` if none. |
| `value` | string | Frozen public value (ranges and inequalities kept as written). |
| `unit` | string | Unit as written (`W m3`, `MW`, `MW/ppm`, `keV`, `MA`, `T`, `m`, `ppm`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-048_cooling_curves.csv
The collisional-radiative cooling curves for Figure 1 (serial BR-L2-A29). One row per temperature sample.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `Te_eV` | number | eV | Electron temperature. |
| `W_Lz_Wm3` | number | W m3 | Tungsten coronal cooling factor. |
| `Ar_Lz_Wm3` | number | W m3 | Argon coronal cooling factor. |
| `anchor` | number | n/a | 1 = computed anchor (drawn as a marker); 0 = illustrative point on the monotone interpolant. |
| `note` | string | n/a | Context. |

## data/KFE-048_budget.csv
The hydrogenic radiation budget and its cross-check for Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `component` | string | n/a | Budget term or cross-check route. |
| `value_MW` | number | MW | Radiated power. |
| `kind` | enum | n/a | `register` (the frozen hydrogenic budget term) or `crosscheck` (the independent ADAS route). |
| `note` | string | n/a | Context. |

## data/KFE-048_headroom.csv
The tungsten core-purity headroom for Figure 3 (serial BR-L2-A29). One row per concentration sample along the
linear tolerance functional.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `c_W_ppm` | number | ppm | Core tungsten concentration in parts per million. |
| `added_Prad_MW` | number | MW | Impurity radiated-power add-on at that concentration (slope 0.19 MW per ppm). |
| `marker` | string | n/a | `controlled` (the 3 ppm specification point) or `uncontrolled` (the 42 ppm point); blank otherwise. |
| `note` | string | n/a | Context. |

## data/KFE-048_cross_check.csv
The independent-route verification of the hydrogenic radiation budget.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `route` | string | n/a | The verification route. |
| `code` | string | n/a | Code / implementation. |
| `quantity` | string | n/a | The quantity compared. |
| `value` | string | n/a | The value or conclusion. |
| `note` | string | n/a | Context. |

## inputs/KFE-048_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `cooling_curves`, `radiation_budget`, `cross_check`,
`tungsten_purity_budget`, `zeff_partition`, `radial_weighting`, `density_sensitivity`, `open_next_step`; each
anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI.

## figures/KFE-048_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

# Data dictionary, KFE-023

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-023_gates.csv  ·  data/KFE-023_gates.json
The public centrepost-integrity gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR` = breeder; `L1` reduced-order, `L2` high-fidelity. The neutronics serials (`BR-L1-A13b`, `BR-L1-A5`, `BR-L1-A13`, `BR-L1-A12`) resolve in the Physics De-Risking Register (KFE-001); `gate 02` / `gate 03` / `gate 04` are the coil, quench, and availability sub-analyses of the same centrepost-integrity line. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Analysis domain (`neutronics`, `neutron-balance`, `damage-shielding`, `design-point`, `coil-structural`, `quench-protection`, `availability-rami`, `sensor-tolerance`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-023_trade.csv
The coverage-versus-protection scan over the inboard-shield thickness at the 9.66 MA design point, breeding mantle
on, plus the mantle-off reference row. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `t_sh_cm` | number | cm | Tungsten-carbide inboard-shield thickness (the scan variable). `ref_mantle_off` is the mantle-off reference. |
| `mantle_cm` | number | cm | Beryllium-multiplied breeding-mantle build, `47 - t_sh`. |
| `net_tbr` | number | - | Net tritium breeding ratio on the 14.06 MeV spectrum. |
| `life_1e22_fpy` | number | fpy | Centrepost life to the 1e22 n/m2 fluence threshold. |
| `life_fischer_fpy` | number | fpy | Centrepost life to the Fischer onset threshold 3.9e22 n/m2 (the binding retirement criterion). |
| `life_1e23_fpy` | number | fpy | Centrepost life to the 1e23 n/m2 fluence threshold. |
| `dpa_per_fpy` | number | dpa/fpy | Centrepost displacement-damage rate. |
| `heat_w` | number | W | Centrepost nuclear heating (cold-mass heat load). |
| `gate` | string | n/a | Gate serial. |

## data/KFE-023_quench.csv
The fused quench-detection channels, their window-statistic signal-to-noise, and the trigger times (gate 03).
Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | enum | n/a | `strain-rate`, `magnetization`, `fused`, or `voltage`. |
| `snr_window` | number | - | Matched-template window-statistic signal-to-noise (blank for voltage detection). |
| `trigger_s` | number | s | Trigger time (blank for the single-channel precursor statistics). |
| `temp_K` | number | K | Conductor temperature at the trigger. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-023_rami.csv
The scheduled-swap plant availability from the renewal model (gate 04). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `cadence` | enum | n/a | `design` (0.22 fpy) or `mid-current` (0.50 fpy). |
| `cadence_fpy` | number | fpy | Cartridge life that sets the swap interval. |
| `mode` | enum | n/a | `dedicated` (the swap is a dedicated outage) or `merged` (swaps merged with otherwise-scheduled maintenance). |
| `availability` | number | - | Steady-state plant availability A. |
| `reference_cf` | number | - | Continuous-duty capacity-factor reference (0.69) for comparison. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-023_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Phi_lim`, `sigma_fea`, `MIITs`, `m_iso`, `A_ded`). `-` if none. |
| `value` | string | Frozen public value (ranges, signs, and exponents kept as written, e.g. `-0.30`, `3.9e22`, `-4.75`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `cm`, `MPa`, `MA2s`, `s`, `W`, `fpy`, `%`, `x` for a factor). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-023_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `radial_build`, `coverage_protection`, `mission_dial`, `neutron_balance`,
`coil_structure`, `quench_protection`, `availability`; each anchor carries `value`, `unit`, and `gate`. The DOI
field is the headline v2 DOI. The triangularity value is written with a Unicode minus in the paper and is
intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-023_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

# Data dictionary, KFE-037

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-037_gates.csv  ·  data/KFE-037_gates.json
The public first-wall-lifetime gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR-L2-A24` = displacement damage and the arc-dpa surviving-defect rate; `BR-L2-A25` = tritium permeation; `BR-L2-A26` = transmutation helium and bubble swelling; `BR-L2-A27` = sputtering and net erosion; `BR-L2-A24-W` = the named tungsten recoil-matrix completion (deferred). |
| `machine` | enum | `breeder` (Hyperion). |
| `layer` | string | Evidence layer: `L2` high-fidelity transport-driven damage analysis. |
| `domain` | string | Result domain (`displacement-damage`, `tritium-permeation`, `transmutation-helium-swelling`, `sputtering-erosion`). |
| `title` | string | The gate's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-037_dpa.csv
The bare-wall and structural displacement-damage accumulation versus full-power-years. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `fpy` | number | fpy | Cumulative full-power-years of exposure. |
| `bare_dpa` | number | dpa | Dose accumulated at the bare-wall NRT rate of 18.85 dpa/fpy (the reduced-order upper bound). |
| `struct_dpa` | number | dpa | Dose accumulated at the structural rate of 9.78 dpa/fpy behind 3 mm of tungsten armor (the design life-driving value). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context, including the two-full-power-year replacement-class crossing. |

## data/KFE-037_hedpa.csv
The helium-to-displacement co-production ratio by neutron spectrum (gate BR-L2-A26). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `spectrum` | string | n/a | `thermal (fission)`, `fast fission`, `14 MeV fusion first wall`. |
| `he_per_dpa_appm` | number | appm/dpa | Helium atoms produced per displacement for that spectrum. The fusion first-wall value (~12) is about 40x the fast-fission value and two orders above the thermal value. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context, including the 226 appm (W) and 117 appm (RAFM) end-of-cycle helium. |

## data/KFE-037_channels.csv
The four damage channels, the code behind each, the frozen result, and the fraction of the admissible limit each reaches
at the service interval (gate serials inline). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | `displacement damage`, `transmutation He / swelling`, `sputtering / erosion`, `tritium permeation`. |
| `gate` | string | n/a | Gate serial (BR-L2-A24 through BR-L2-A27). |
| `code` | string | n/a | The code(s) that produced the result. |
| `frozen_result` | string | n/a | The headline frozen value for that channel. |
| `fraction_of_limit` | number | - | The fraction of that channel's admissible limit reached over the ~2 fpy service interval (1.0 = reaches the limit and binds). Blank for permeation, which is a steady boundary-condition requirement rather than a consumed fraction. |
| `role` | enum | n/a | `life-limiter`, `subdominant`, or `requirement`. |
| `note` | string | n/a | Context. |

## data/KFE-037_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Gamma_w`, `R_dpa_struct`, `He/dpa`, `J_T`). `-` if none. |
| `value` | string | Frozen public value (scientific notation and signs kept as written, e.g. `9.78`, `18.85`, `1.35e-2`, `5.16e14`, `-0.30`). |
| `unit` | string | Unit as written (`MW`, `MA`, `T`, `m`, `dpa/fpy`, `appm/dpa`, `atoms/ion`, `m-2 s-1`, `MW/m2`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-037_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `neutron_field`, `displacement_damage`, `transmutation_helium`, `swelling`, `sputtering`,
`permeation`, `lifetime`, `materials`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2
DOI. The triangularity value is written with a Unicode minus in the paper and is intentionally omitted from
`require_present` to avoid a false ASCII substring miss.

## figures/KFE-037_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

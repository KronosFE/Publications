# Data dictionary, KFE-109

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-109_gates.csv  ·  data/KFE-109_gates.json
The public acceptance-criteria roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `BR-L1-A9`, `KX-L1-A15`, `KFE-CF-SH-120`, `KFE-CF-SH-122`, `KFE-CF-SH-123`, `KFE-CF-SH-125`). `BR` = breeder reduced-order; `KX` = cross-machine reduced-order; `KFE-CF-SH` = control-function subsystem-hardening. |
| `machine` | enum | `breeder` (all balance-of-plant anchors here serve the Hyperion breeder; the burner plug coil appears only as the distinct-magnet contrast). |
| `domain` | string | Physics domain (`thermal-balance`, `passive-safety`, `walk-away-transient`, `cryogenic-envelope`, `refrigeration-penalty`, `load-balancing`, `vacuum-scheduling`, `power-conversion`, `control-backbone`, `activation-inventory`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated at the ratified point, or constructed on a demonstrated envelope) or `deferred` (the balance-of-plant-level decay-heat surrogate, with its named next step). |

## data/KFE-109_canonical_anchors.csv
The frozen design-point and balance-of-plant anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross` (the burner plug coil, a distinct device). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `P_fus`, `P_n`, `P_th`, `mdot`, `B_cp`, `dT_cp`, `wpw_plant`, `eta_DEC`). |
| `value` | string | Frozen public value (e.g. `85.04`, `95.2`, `91.7`, `0.203`, `711`, `16.84`, `49.5`, `219`, `0.49`). |
| `unit` | string | Unit as written (`MW`, `kg/s`, `K`, `C`, `T`, `W/W`, `Pa`, `m2`, `%`, `-`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-109_power.csv
The power balance and coolant duty (anchor BR-L1-A9). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | The power-balance quantity (fusion power, neutron power, charged-particle power, energy multiplication, blanket thermal power, coolant mass flow, coolant temperature rise). |
| `value` | number | varies | Frozen value (85.04, 67.79, 17.25, 1.15, 95.2, 91.7, 200). |
| `unit` | string | n/a | Unit as written (`MW`, `-`, `kg/s`, `K`). |
| `kind` | enum | n/a | `source`, `neutron`, `charged`, `factor`, `thermal`, `coolant` (sets the bar colour / role). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-109_decay.csv
The post-shutdown decay heat and radiative-equilibrium wall temperature (anchor BR-L1-A9). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `time_s` | number | s | Time after shutdown (1 to 86400). |
| `P_d_MW` | number | MW | Decay heat following t^-0.203 through the anchors 0.95 MW at 1 s and 0.095 MW (95 kW) at one day. |
| `T_eq_C` | number | C | Radiative-equilibrium wall temperature from the Stefan-Boltzmann balance (711 C at 1 s to 290 C at one day). |
| `ceiling_C` | number | C | The about 710 C sub-damage ceiling, never crossed. |
| `kind` | enum | n/a | `anchor` (a frozen endpoint) or `curve` (an intermediate sample of the power law). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-109_penalty.csv
The cryogenic refrigeration penalty (anchor BR-L1-A9). Drives Figure 3(a).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `T_c_K` | number | K | Cold-end temperature (4.5 to 80). |
| `wpw_ideal` | number | W/W | Ideal Carnot specific power, (T_h - T_c)/T_c with T_h = 300 K (65.7 at 4.5 K). |
| `wpw_plant` | number | W/W | Plant specific power at 30 percent of Carnot (219 at 4.5 K). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-109_magnets.csv
The two distinct magnets (anchor KX-L1-A15). Drives Figure 3(b).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `magnet` | string | n/a | `centrepost` or `plug coil`. |
| `machine` | enum | n/a | `breeder` or `burner` (the two distinct products). |
| `field_T` | number | T | Governing peak field (16.84 centrepost, 26.49 plug). |
| `margin_K` | number | K | Current-sharing temperature margin (49.5 centrepost, 37.1 plug). |
| `load_fraction` | number | - | Operating current over critical current (0.27 centrepost, 0.43 plug). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-109_vacuum.csv
The torus pump-down (anchor BR-L1-A9; KFE-CF-SH-123).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `time_s` | number | s | Time into the pump-down. |
| `pressure_Pa` | number | Pa | Chamber pressure, falling toward the outgassing-limited base near 1e-7 Pa, passing 1e-3 Pa within a few seconds. |
| `note` | string | n/a | Plain-language note on the stage. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-109_conversion.csv
The two power-conversion routes (anchor BR-L1-A9).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `route` | string | n/a | `breeder thermal cycle`, `burner plant`, or `burner module`. |
| `machine` | enum | n/a | `breeder` or `burner`. |
| `efficiency` | number | - | Conversion efficiency (0.35 representative mid-30 percent breeder cycle; 0.49 burner plant; 0.70 burner module). |
| `kind` | enum | n/a | `thermal` or `direct`. |
| `gate` | string | n/a | Anchor serial. |

## inputs/KFE-109_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `thermal`, `decay_heat`, `cryogenics`, `vacuum`, `conversion`, `magnets`, `codes`; each
anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. Generic values (the 8 T on-axis field,
the 36 m^2 radiating area, the 300 K ambient, the 350 to 550 C loop range, the 200 K rise) are too generic for a
substring match and are intentionally omitted from `require_present`.

## figures/KFE-109_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file(s) the figure is generated from. |

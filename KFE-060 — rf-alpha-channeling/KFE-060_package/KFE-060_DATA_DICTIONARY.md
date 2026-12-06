# Data dictionary, KFE-060

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-060_gates.csv  ·  data/KFE-060_gates.json
The public channeling gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BU-L2-A8`, `BU-L1-A1`, `SC-BU-2`). `BU` = burner; `SC` = scenario / configuration; `KX` = cross-machine; `L1` reduced-order, `L2` higher-fidelity kinetic. A suffix (e.g. `KX-L1-A3-BU`) marks a machine slice. |
| `machine` | enum | `burner` or `cross` (a cross-machine result). |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `SC`). |
| `domain` | string | Physics domain (`channeling-kinetics`, `power-ledger`, `classical-split`, `operating-point`, `resonance`, `microstability`, `verification`, `reduced-model`, `plug-localisation`). |
| `title` | string | The gate's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the honest gate or a secondary caveat, named openly). |

## data/KFE-060_canonical_anchors.csv
The frozen reference operating-point anchors and the channeling quantities.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `P_fus`, `phi_i`, `e phi_i / T_i`, `E_c`, `F_i`, `f_ci`, `eta_DEC`). `-` if none. |
| `value` | string | Frozen public value (signs, exponents and ranges kept as written, e.g. `1.318`, `4298.5`, `2.764`, `0.748`). |
| `unit` | string | Unit as written (`-`, `MW`, `keV`, `MeV`, `T`, `MHz`, `deg`, `%`, `1e20 /m3`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-060_recoverable.csv
The recoverable charged fraction, collisional baseline versus RF-channeled (gate BU-L2-A8). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `label` | string | n/a | The case (`collisional baseline`, `classical ion-heating ceiling`, `RF-channeled`). |
| `fraction_percent` | number | % | The recoverable charged fraction (8, 74.8, 80). |
| `kind` | enum | n/a | `baseline`, `reference`, or `channeled`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-060_rf_ledger.csv
The RF and channeling power ledger (gate BU-L2-A8). Drives Figure 2. The ledger closes only under plug localisation.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `label` | string | n/a | The ledger line (full-volume warm fill; plug-localised warm fill, full balance and injection only; channeled recovery). |
| `value_MW` | number | MW | The headline value plotted (upper bound for a range). |
| `range_low_MW` | number | MW | Lower bound of the range (equal to value for a single value). |
| `range_high_MW` | number | MW | Upper bound of the range. |
| `kind` | enum | n/a | `precluded`, `cost`, or `recovery`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-060_power_branches.csv
The fusion power branch ledger at the frozen burner point (gates BU-L1-A1, ENV-A4-BU).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `branch` | string | n/a | The branch (`D-3He`; `D-D and D-T (parasitic)`; `total fusion power`; `neutron power`). |
| `power_MW` | number | MW | Power in that branch (3868.0; 430.5; 4298.5; 233.95). |
| `kind` | enum | n/a | `charged`, `mixed`, `total`, or `neutron`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-060_mms.csv
The method-of-manufactured-solutions convergence of the finite-volume velocity-diffusion discretisation (gate KX-L1-A6).
Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `cells` | number | - | Number of velocity cells N (20 to 640, doubling). |
| `h` | number | - | Cell spacing. |
| `L2_error` | number | - | L2 error against the manufactured solution. |
| `observed_order` | number | - | Observed order of accuracy between successive levels; reaches 1.98. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-060_resonance.csv
The deuterium cyclotron harmonic ladder across the field profile (gate SC-BU-2).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `harmonic_n` | number | - | Cyclotron harmonic number (1, 2, 3). |
| `location` | string | n/a | `central cell` (B 5.50 T) or `mirror throat` (B 17 T). |
| `B_T` | number | T | Field at that location. |
| `f_res_MHz` | number | MHz | Resonant frequency n f_ci; the fundamental at the throat is 128.7 MHz. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## inputs/KFE-060_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `reference_operating_point`, `channeling_ledger`, `verification`, `codes`; each anchor carries `value`,
`unit`, and `gate`. The DOI field is the headline v2 DOI. The plug density ratio 16 and the mirror-throat field 17 T are
too generic for a substring match and are intentionally omitted from `require_present`.

## figures/KFE-060_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

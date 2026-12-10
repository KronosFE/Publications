# Data dictionary, KFE-064

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-064_gates.csv  ·  data/KFE-064_gates.json
The public tandem-mirror plug anchor roster. One row per anchor.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `AG-CX-01`, `AG-CX-02`, `KX-L1-A2`, `BU-L1-A1`). `AG` = Aegis housing; `BU` = burner; `KX` = cross-machine; `CX` marks a coupled plug-physics anchor; `L1`/`L2` reduced-order / higher-fidelity. |
| `machine` | enum | `burner` or `cross` (a cross-machine result). |
| `domain` | string | Physics domain (`potential-formation`, `design-space`, `microstability`, `kinetics`, `regime`, `power-balance`). |
| `title` | string | The anchor's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the open three-dimensional kinetic confirmation or a secondary caveat, named openly). |

## data/KFE-064_canonical_anchors.csv
The frozen plug-physics anchors and the reference operating point.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `z_t/L_m`, `Delta phi`, `R`, `e phi_i / T_i`, `phi_i`, `T_e`, `Q_E`, `gamma/omega_ci`, `eta`). `-` if none. |
| `value` | string | Frozen public value (signs, exponents and ranges kept as written, e.g. `0.24`, `0.38`, `16`, `2.76`, `248.7`, `89.7`). |
| `unit` | string | Unit as written (`-`, `keV`, `T`, `MeV`, `deg`, `%`, `T_i`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-064_pareto.csv
The density-ratio-potential Pareto (anchor AG-CX-02). Drives Figure 2 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `R` | number | - | Plug-to-central density ratio n_plug/n_c (12, 14, 16, 18, 20, 24). |
| `phi_i_keV` | number | keV | Plug ambipolar potential; saturates near 249 keV (248.7 at R 16, 261.8 at R 24). |
| `Q_E` | number | - | Engineering gain (0.82, 1.15, 1.318, 1.53, 2.73, 23.5). |
| `dlnQE_dlnR` | string | - | Local logarithmic gain sensitivity from the tabulated Q_E (about 1.1 to about 12). |
| `point` | enum | n/a | `canonical` for R 16, `margin` for R 14, else `-`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-064_stabilizer.csv
The end-cell DCLC-type stabilizer scan (anchor AG-CX-03). Drives Figure 3 and Table 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `f_s` | number | - | Energetic isotropic stabilizer fraction (0.00, 0.15, 0.30, 0.45). |
| `gamma_over_wci` | number | - | Normalised DCLC-type growth rate (0.037, 0.024, 0.011, 0.0 when suppressed). |
| `amplitude_x_noise` | number | - | Saturated fluctuation amplitude relative to the numerical noise floor (145, 55, 12, 3). |
| `suppressed` | enum | n/a | `yes` once no clean exponential growth remains (f_s 0.45), else `no`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-064_potential_profile.csv
The axial plug potential profiles (anchor AG-CX-01). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `z_over_Lm` | number | - | Normalised axial position (-0.6 to 0.6). |
| `ephi_over_Ti_perp` | number | - | Normalised potential for a perpendicular load: a single non-confining midplane spike. |
| `ephi_over_Ti_slosh` | number | - | Normalised potential for the 50-degree sloshing load: twin off-midplane peaks at z/L_m 0.24 with a confining well of depth 0.38 T_i. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-064_turning_point.csv
The sloshing turning-point geometry (anchor AG-CX-01).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `theta_deg` | number | deg | Sloshing pitch angle at the midplane. |
| `csc2_theta` | number | - | Turning mirror ratio B_t/B_0 = csc-squared(theta) (1.00 at 90 deg, 1.70 at 50 deg). |
| `z_t_over_Lm` | number | - | Resulting off-midplane peak position in the plug field profile (0 at 90 deg, 0.24 at 50 deg). |
| `operating` | enum | n/a | `yes` at the 50-degree operating choice, else `no`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-064_tail.csv
The non-Maxwellian plug distribution (anchor AG-CX-04).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `E_over_Ti` | number | - | Ion energy in units of the central-cell ion temperature (0 to 12). |
| `f_maxwellian` | number | - | Normalised Maxwellian bulk distribution (log-plotted). |
| `f_nonmaxwellian` | number | - | Normalised injection-shaped distribution with a supra-thermal shoulder above E 4 T_i. |
| `suprathermal` | enum | n/a | `yes` for the shoulder region E > 4 T_i, else `no`. |
| `gate` | string | n/a | Anchor serial. |

## inputs/KFE-064_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `potential_formation`, `density_ratio_pareto`, `microstability`, `tail`, `regime`,
`reference_operating_point`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2
DOI. Generic values (the plug density ratio 16, the pitch angle 50, the central-cell ion temperature 90) are too generic
for a substring match and are intentionally omitted from `require_present`.

## figures/KFE-064_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

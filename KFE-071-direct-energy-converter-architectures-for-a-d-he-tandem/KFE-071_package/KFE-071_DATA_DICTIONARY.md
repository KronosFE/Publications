# Data dictionary, KFE-071

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-071_gates.csv  ·  data/KFE-071_gates.json
The public direct-energy-converter anchor roster. One row per anchor.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `BV-10`, `AG-CX-12`, `MV-CX-27`, `BU-L1-A10`). `AG` = Aegis housing; `BU` = burner; `BV`/`MV` = baseline/MetroVolt-housing converter anchors; `CX` marks a coupled converter-physics anchor; `L1`/`L2` reduced-order / higher-fidelity. |
| `machine` | enum | `burner` or `cross` (a cross-machine result). |
| `domain` | string | Physics domain (`spectrum`, `conversion`, `power-balance`, `power-interface`, `engineering`). |
| `title` | string | The anchor's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (grid erosion and lifetime, the full electromagnetic grid PIC, or a staged-build collector, named openly). |

## data/KFE-071_canonical_anchors.csv
The frozen converter anchors, the system power balance, and the reference operating point.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `phi_i`, `<E>`, `w`, `eta_DEC`, `eta_grid`, `eta_max`, `sigma_acc`, `f_dir`, `P_ax`, `Q_E`). `-` if none. |
| `value` | string | Frozen public value (signs, exponents and ranges kept as written, e.g. `248.7`, `428.5`, `0.30`, `0.727`, `0.93`, `2719.7`, `1.318`). |
| `unit` | string | Unit as written (`-`, `keV`, `MW`, `MWe`, `T`, `MeV`, `%`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-071_spectrum.csv
The common end-loss spectrum (anchor BV-10). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `E_keV` | number | keV | End-loss ion total energy E = q phi_i + residual (249 to 920). |
| `f_flux_weighted` | number | - | Flux-weighted Maxwellian (shape-2 Gamma) distribution, normalised to a peak of 1; peaks near 340 keV, mean 428.5 keV. |
| `marker` | enum | n/a | Reserved marker column (`-`). Key values (mean 428.5, percentiles 262/845, barrier 248.7) are annotated by the figure script. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-071_electrostatic.csv
The periodic electrostatic collector efficiency versus stage count (anchor BV-10). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `M_stages` | number | - | Number of retarding stages M (1 to 12). |
| `eta_optimal` | number | - | Module conversion efficiency under energy-optimal (quantile) spacing: 0.727 at M 3, 0.834 at M 6, approaching the ceiling 0.93. |
| `eta_uniform` | number | - | Module conversion efficiency under uniform-voltage spacing (reaches 0.70 only near M 13). |
| `point` | enum | n/a | `canonical` for M 3 (meets 0.70), `six-stage` for M 6, else `-`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-071_twdec.csv
The traveling-wave DEC acceptance law (anchor AG-CX-12). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `sigma_E` | number | - | Fractional beam energy spread (0.00 to 0.60). |
| `eta_TW` | number | - | Extraction efficiency eta_max exp(-sigma_E^2/(8 sigma_acc^2)) with eta_max 0.80, sigma_acc 0.18: 0.80 on resonance, 0.57 at the raw 0.30 spread. |
| `regime` | enum | n/a | `pre-bunched` for sigma_E below 0.10, `raw-spread` at 0.30, else `-`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-071_powerbalance.csv
The burner DEC power-balance decomposition (anchor BU-L1-A10). Drives Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `component` | string | n/a | Power-balance component (axial end-loss, DEC electrical output, thermal recovery, gross, recirculating, net). |
| `power_MWe` | number | MWe (MW for the axial end-loss) | Frozen value (2719.7, 1903.8, 1618.2, 3522.0, 2672.0, 850). |
| `kind` | enum | n/a | `input`, `direct`, `thermal`, `gross`, `recirc`, `net`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-071_architectures.csv
The direct-energy-converter architecture down-select.

| Column | Type | Description |
|--------|------|-------------|
| `architecture` | string | Candidate collector family. |
| `eta_at_raw_spread` | string | Module efficiency at the raw 0.30 spread (or the architecture's defining character for a staged build). |
| `status` | string | `validated baseline`, `second-stage option`, or `staged build`. |
| `serial` | string | Anchor serial (BV-10, AG-CX-12, AG-CX-09, AG-CX-13, AG-CX-10). |

## inputs/KFE-071_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `end_loss_spectrum`, `electrostatic_collector`, `traveling_wave`, `stage_strategy`,
`downstream_conversion`, `power_balance`, `reference_operating_point`, `codes`; each anchor carries `value`, `unit`, and
`gate`. The DOI field is the headline v2 DOI. Generic values (the module efficiency 0.70, the routing fraction 0.495, the efficiency floor 0.49, the
ion temperature 90 keV) are carried in the prose and omitted from `require_present`.

## figures/KFE-071_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

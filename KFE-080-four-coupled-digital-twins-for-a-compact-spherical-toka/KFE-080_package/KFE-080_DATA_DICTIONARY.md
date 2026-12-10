# Data dictionary, KFE-080

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline. The numerical core and the magnet twin are demonstrated; the deferred rows name the pre-registered
targets and the one open engineering item openly.

## data/KFE-080_gates.csv  *  data/KFE-080_gates.json
The public acceptance-criteria roster. One row (object) per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L1-A12`, `KFE-CF-SH-096`, `KX-L1-A20`). `BR`/`KX` lineage; `CF` a cross-cutting control feature; `L1` reduced-order, `L2` high-fidelity. |
| `machine` | enum | `breeder` or `cross` (a cross-cutting computation/control method). |
| `layer` | string | Evidence layer / family (`L1` reduced-order, `L2` high-fidelity). |
| `domain` | string | Physics or method domain (`equilibrium`, `co-simulation`, `uncertainty`, `quench-detection`, `quantum-sensing`, `magnets`, `surrogate`, `self-consistency`, `reduced-order`, `counterfactual`, `engineering`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (a controlled numerical experiment or a frozen twin-synthetic result, re-run and matched) or `deferred` (a pre-registered target or an open engineering item, named openly). |

## data/KFE-080_canonical_anchors.csv
The frozen design-point, numerical, magnet-twin and architecture anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable name of the anchor. |
| `symbol` | string | Symbol used in the paper (e.g. `Q`, `p_GS`, `AUC_F`, `dT_cp`). |
| `value` | string/number | The frozen value (ranges written as text, e.g. `50 to 100`). |
| `unit` | string | Physical unit (`-` for dimensionless). |
| `gate` | string | Gate serial. |

## data/KFE-080_numerics.csv
The demonstrated numerical-core and architecture anchors (gates KFE-CF-SH-031, SH-096, SH-027/095, SH-032, SH-026,
SH-093, SH-028, SH-030).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | The metric or anchor name. |
| `value` | string/number | mixed | The frozen value (ranges written as text). |
| `unit` | string | n/a | Physical unit (`-` dimensionless; `%`, `x`, `ms`). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-080_gs_convergence.csv
The five-point Grad-Shafranov convergence sweep (gate KFE-CF-SH-031, C2). Drives Figure A.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `h_m` | number | m | Grid spacing. |
| `rms_psi` | number | - | Relative RMS poloidal-flux error against the manufactured solution; falls from 2.9e-3 to 8.3e-5 at a fitted order of 1.97. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-080_multirate_defect.csv
The multi-rate co-simulation energy defect (gate KFE-CF-SH-096, C4). Drives Figure B.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `dt_macro` | number | - | Macro-step at which the twins reconcile (dimensionless in the closed Hamiltonian test). |
| `energy_defect` | number | - | Relative energy defect |dE|/E0 from freezing the coupling over the macro-step; falls linearly at a fitted asymptotic order of 0.94. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-080_coverage.csv
The ensemble-Kalman credible-interval coverage experiment (gates KFE-CF-SH-027/095, C3). Drives Figure C.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `nominal` | number | - | Nominal credible level. |
| `emp_M16` | number | - | Empirical coverage at ensemble size 16 (over-confident, below the diagonal). |
| `emp_M64` | number | - | Empirical coverage at ensemble size 64 (intermediate). |
| `emp_M256` | number | - | Empirical coverage at ensemble size 256 (inside the +/-3% band, on the diagonal). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-080_roc_indices.csv
The fused quench-precursor detection indices and operating points (gate KX-L1-A20). Drives Figure D.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | The detector channel (strain-rate, magnetization, or their fusion). |
| `d_prime` | number | - | Equal-variance detection index; the fused index 3.38 is the quadrature sum of 2.00 and 2.78. |
| `auc` | number | - | Area under the ROC implied by the detection index (Phi(d_prime/sqrt(2))). |
| `tpr_1pct` | number | - | True-positive rate at a 1% false-positive rate. |
| `tpr_0p1pct` | number | - | True-positive rate at a 0.1% false-positive rate. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## inputs/KFE-080_public_anchors.json
The frozen public-canon anchor deck used by `scripts/KFE-080_verify_canon.py`. Carries `require_present` (the public
values that must appear in the paper HTML) and the design-point, numerics, magnet-twin and architecture anchors, each
with its gate serial. No internal values, no compute-environment hardware detail, no IP, no financials.

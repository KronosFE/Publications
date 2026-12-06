# Data dictionary, KFE-079

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline. This record demonstrates a reduced flux surrogate and sets the acceptance-gated path to the full neural
operator; the deferred rows name the open items openly.

## data/KFE-079_gates.csv  ·  data/KFE-079_gates.json
The public transport-emulation gate roster. One row (object) per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A12`, `BR-L2-A18`, `KX-L1-A11`). `BR`/`KX` lineage; `L1` reduced-order, `L2` high-fidelity (gyrokinetic/DFT); a suffix (e.g. `BR-L2-A18b`, `BR-L2-A12-neural`) marks a sub-case or a deferred refinement. |
| `machine` | enum | `breeder` or `cross` (a cross-cutting computation/control method). |
| `layer` | string | Evidence layer / family (`L1` reduced-order, `L2` high-fidelity). |
| `domain` | string | Physics or method domain (`equilibrium`, `surrogate`, `gyrokinetics`, `transport`, `reproducibility`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an open refinement or a pre-registered target, named openly). |

## data/KFE-079_canonical_anchors.csv
The frozen design-point and surrogate/ground-truth/latency anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable name of the anchor. |
| `symbol` | string | Symbol used in the paper (e.g. `Q`, `gamma`, `tau_E`, `t_eq`). |
| `value` | string/number | The frozen value (ranges written as text, e.g. `1.19 to 12.44`). |
| `unit` | string | Physical unit (`-` for dimensionless). |
| `gate` | string | Gate serial. |

## data/KFE-079_surrogate_metrics.csv
The demonstrated flux-surrogate metrics and the ground truth they are anchored to (gates BR-L2-A12, BR-L2-A18,
BR-L1-A11, KX-L1-A11).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | The metric or anchor name. |
| `value` | string/number | mixed | The frozen value (ranges written as text). |
| `unit` | string | n/a | Physical unit (`-` for dimensionless; `c_s/a`, `s`, `ms`, `%`, `x`). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-079_degree_selection.csv
The operator-order selection (gate BR-L2-A12). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `degree` | integer | n/a | Polynomial degree of the ridge flux operator. |
| `heldout_rmse_Q` | number | Q units | Held-out root-mean-square error in the fusion gain at that degree. |
| `selected` | enum | n/a | `yes` for the selected degree-three knee, `no` otherwise. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-079_gk_spectrum.csv
The linear-gyrokinetic growth-rate spectrum (gates BR-L2-A18, A18c). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `ky_rho_s` | number | n/a | Binormal wavenumber normalised to the ion-sound gyroradius. |
| `gamma_PT_cs_a` | number | c_s/a | Linear growth rate for the positive-triangularity reference. |
| `gamma_NT_cs_a` | number | c_s/a | Linear growth rate for the negative-triangularity (delta = -0.30) configuration. |
| `suppression_pct` | number | % | Per-wavenumber suppression, (1 - gamma_NT / gamma_PT) as a percentage; stays in the 31 to 60% band across the resolved range. |
| `anchor` | enum | n/a | `yes` for the byte-reproduced anchor row (gamma = +0.318 c_s/a), `no` otherwise. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-079_latency.csv
The per-call inference latency map (gates KX-L1-A11, BR-L2-A12). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `component` | string | n/a | The solver or operator (free-boundary solve, equilibrium operator, demonstrated surrogate, neural-operator target, model-free fast loop, shadow-lead budget). |
| `latency_ms` | number | ms | Inference latency per call in milliseconds (the fast loop and surrogate are sub-millisecond). |
| `tier` | enum | n/a | `reference`, `shadow`, `fast`, or `budget`. |
| `status` | enum | n/a | `demonstrated`, `target`, or `replaced`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## inputs/KFE-079_public_anchors.json
The frozen public-canon anchor deck used by `scripts/KFE-079_verify_canon.py`. Carries `require_present` (the public
values that must appear in the paper HTML) and the design-point, surrogate, ground-truth and latency anchors, each with
its gate serial. No internal values, no compute-environment hardware detail, no IP, no financials.

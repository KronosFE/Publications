# Data dictionary, KFE-026

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline.

## data/KFE-026_gates.csv  ·  data/KFE-026_gates.json
The public quench-detection gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Register serial, stable across versions (e.g. `KX-L1-A20`). `KX` = Kronos cross-cutting; `L1` reduced-order / analytical, `L2` high-fidelity; a `KFE-CF-` serial is a control-and-view (operational verifier) item; `register item 36` is a frozen timing anchor. |
| `machine` | enum | `breeder`, `burner`, or `shared` (the detector serves both magnets). |
| `layer` | string | Evidence layer: `L1` reduced-order / analytical, `L2` high-fidelity / verifier. |
| `domain` | string | Domain (`quench-detection`, `nv-sensing`, `magnet-margin`, `timing`, `state-estimation`, `verifier`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed hardware number). |

## data/KFE-026_roc.csv
The three detectors and their frozen detection metrics. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | `fibre-Bragg strain-rate`, `magnetization (NV)`, or `fused (strain-rate + magnetization)`. |
| `window_mean` | number | - | Matched-filter window-statistic mean mu_z at the frozen operating point. |
| `auc` | number | - | Area under the receiver-operating characteristic, AUC = Phi(mu_z / sqrt(2)). |
| `tpr_1pct` | number | - | True-positive rate at a 1% false-positive rate (the protection-trip operating point). |
| `tpr_01pct` | number | - | True-positive rate at a 0.1% false-positive rate. |
| `gate` | string | n/a | Register serial. |
| `note` | string | n/a | Context. |

## data/KFE-026_nvsensor.csv
The in-winding NV shot-noise sensitivity scaling against ensemble size (gate KX-L1-A22). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `N_NV` | number | - | NV ensemble size (number of centres). |
| `dB_pT_per_rtHz` | number | pT/sqrt(Hz) | Shot-noise-limited sensitivity; scales as N_NV^(-1/2). |
| `kind` | enum | n/a | `operating` (the conservative in-winding operating point, N_NV 1e12) or `scaling` (a point on the N_NV^(-1/2) curve). |
| `gate` | string | n/a | Register serial. |
| `note` | string | n/a | Context. |

## data/KFE-026_retention.csv
The precursor area under the ROC under NV degradation (gates KFE-CF-SH-037, KX-L1-A12). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `configuration` | string | n/a | The detector configuration. |
| `auc` | number | - | Area under the ROC in that configuration. |
| `kind` | enum | n/a | `operating`, `fallback`, `backup`, or `floor` (the protective floor at 39x NV degradation). |
| `gate` | string | n/a | Register serial. |
| `note` | string | n/a | Context. |

## data/KFE-026_magnets.csv
The two distinct magnets on their own critical surfaces at the design tape current (gate KX-L1-A15).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `magnet` | string | n/a | `breeder centrepost` or `burner plug (separate product)`. |
| `field_T` | number | T | Peak field on that magnet. |
| `I_c_per_tape_A` | number | A | Critical current per tape on that magnet's critical surface at operating temperature. |
| `f_load` | number | - | Load fraction I_tape / I_c(B, T_op) at the design tape current (80 A). |
| `delta_T_K` | number | K | Current-sharing temperature margin T_cs - T_op. |
| `gate` | string | n/a | Register serial. |
| `note` | string | n/a | Context. |

## data/KFE-026_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`, `burner`, or `shared`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `AUC_F`, `mu_zF`, `gamma_NV`, `dB_sens`, `dT_cp`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `1.3e-3`, `1e12`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `ms`, `K`, `A`, `GHz/T`, `pT/sqrt(Hz)`, `kHz`, `MeV`, `dpa/fpy`, `x` for a factor). `-` if dimensionless. |
| `gate` | string | Register serial the value resolves to. |

## inputs/KFE-026_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `detection`, `precursors`, `nv_sensor`, `miits_lead`, `two_magnets`, `retention`,
`neutron_environment`, `open_item`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2
DOI. The triangularity value is written with a Unicode minus in the paper; only its ASCII magnitude substring (0.30)
is required to avoid a false miss.

## figures/KFE-026_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

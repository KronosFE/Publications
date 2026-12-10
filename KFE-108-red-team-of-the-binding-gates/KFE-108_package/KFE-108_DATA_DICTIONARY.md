# Data dictionary, KFE-108

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline. Every headline is a conservative reduced-order screening bound, not a banked high-fidelity result.

## data/KFE-108_gates.csv  ·  data/KFE-108_gates.json
The public red-team gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR-CX-07` = W1 current-drive binding gate; `BR-L2-A19` = W1 advanced beta-headroom closure; `BR-L1-A5` = W2 literal-recipe tritium; `BR-L2-A11h` = W2 multiplier-independent closure; `BR-SX-12` = W2 CAD centrepost consistency; `BR-SX-02` = W3 reduced-standoff materials-test port; `AG-CX-02` = burner plug-density entry gate and Pareto; `AG-CX-05` = plug thermal-barrier lever; `AG-DR-03` = plug centrifugal alternative (open rotational-stability gate); `BR-L2-A1c` = negative-triangularity confinement basis; `HX-17` = TGLF cross-check; `KX-L1-A5` = Sobol sensitivity; `KX-L1-A15` = the two distinct magnets. |
| `machine` | enum | `breeder` (Hyperion), `burner` (D-3He tandem mirror), or `cross-cutting`. |
| `layer` | string | Evidence layer: `L1` design-point, `L2` high-fidelity transport/turbulence, `CX` cross-cutting/edge analysis, `SX` structural/neutronics analysis, `DR` design/rotational alternative. |
| `domain` | string | Result domain (current-drive, tritium, materials-testing, plug-density, plug-thermal-barrier, plug-centrifugal, confinement, sensitivity, magnets). |
| `title` | string | The gate's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched), `screening-bound` (a conservative reduced-order bound promoted to validation), or `open` (a gate the analysis opens rather than closes). |

## data/KFE-108_margins.csv
The normalised gate margins at the frozen design point. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | The gate (current drive W1, tritium closure W2, materials-test rate W3, plug density, external kink). |
| `machine` | enum | n/a | `breeder` or `burner`. |
| `margin` | number | - | Normalised gate margin, each gate normalised to its own pass threshold (achieved/threshold). Current drive = P_fus/P_CD = 85.04/118.5 = 0.72; tritium = net TBR/threshold = 1.026/1.05 = 0.98; materials-test rate = first-wall/target = 18.85/19.7 = 0.96; plug density = attainable/required density ratio = 1/16 = 0.06; external kink = 1.15 (clears). |
| `binds` | enum | n/a | `yes` if the margin is below the pass line, `no` if it clears. |
| `threshold` | number | - | The pass threshold (1.0). |
| `closing_lever` | string | n/a | The promoted closing lever for a binding gate. |
| `serial` | string | n/a | Gate serial. |
| `note` | string | n/a | How the margin is normalised. |

## data/KFE-108_w1_currentdrive.csv
The W1 current-drive burden and the beta-headroom levers. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | The quantity (P_CD baseline, P_fus, P_CD advanced, f_bs baseline/advanced, efficiency/density/source gains, P_CD ratio, beta ceiling use). |
| `value` | number | per unit | The frozen value. |
| `unit` | string | n/a | Unit as written (MW, -, x, %). |
| `kind` | enum | n/a | `burden`, `reference`, `lever`, `result`, or `mission`. |
| `serial` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-108_tbr_stack.csv
The W2 multiplier-independent tritium-closure stack. Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | string | n/a | The step index (0 start, 1 to 4 levers) or `ref` for a reference line. |
| `label` | string | n/a | The lever name or reference label. |
| `tbr_after` | number | - | Cumulative net TBR after this step. |
| `increment` | number | - | The step's first-order uplift. |
| `kind` | enum | n/a | `start`, `lever`, `bound`, `threshold`, or `consistency`. |
| `serial` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. The per-lever allocation is an illustrative first-order allocation of the published uplift (start 1.026, upper bound 1.204); the true combination is sub-additive, so 1.204 is an upper bound. The reference rows are the published endpoints: the 1.05 self-sufficiency threshold, the blanket-thickness scan (1.2407 at 65 cm) and the CAD centrepost scan (1.0537). |

## data/KFE-108_plug_alt.csv
The burner plug-density gate and its alternatives. Drives Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `alternative` | string | n/a | The architecture (frozen electrostatic plug, hot-electron thermal barrier, centrifugal rotating mirror, higher-field plug coil). |
| `required_ratio` | number | - | The required plug-to-central density ratio n_p/n_c. |
| `verdict` | enum | n/a | `baseline`, `promote`, or `ruled out`. |
| `serial` | string | n/a | Gate serial. |
| `note` | string | n/a | The basis for each alternative. |

## data/KFE-108_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `P_fus`, `f_bs`, `np_nc`, `phi_i`). `-` if none. |
| `value` | string | Frozen public value (scientific notation and signs kept as written). |
| `unit` | string | Unit as written (`MW`, `MA`, `T`, `m`, `%`, `dpa/fpy`, `keV`, `x`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-108_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `breeder_design_point`, `burner_design_point`, `w1_current_drive`, `w2_tritium`, `w3_materials_test`,
`burner_plug_gate`, `sensitivity`, `high_fidelity_anchors`, `method`; each anchor carries `value`, `unit`, and `gate`.
The DOI field is the headline v2 DOI. The triangularity value is written with a Unicode minus in the paper and is
intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-108_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

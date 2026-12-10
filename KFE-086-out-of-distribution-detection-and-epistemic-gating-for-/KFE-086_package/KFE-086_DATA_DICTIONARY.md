# Data dictionary, KFE-086

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-086_gates.csv  ·  data/KFE-086_gates.json
The public acceptance-criteria roster for the epistemic-gating stack. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor or monitor serial, stable across versions (`KX-L1-A1` envelope, `KX-L1-A7` ledger, `KX-L1-A14` uncertainty, `KX-L1-A6` verification; monitor serials `KFE-CF-SH-040` out-of-distribution detector, `KFE-CF-SH-075` ledger monitor). `KX` = cross-machine reduced-order; `KFE-CF-SH` = cross-cutting subsystem-hardening monitor. |
| `machine` | enum | `cross` (the gating stack is cross-cutting, spanning the breeder and the burner). |
| `domain` | string | The gating-layer domain (`validated-envelope`, `ood-detection`, `extrapolation-ledger`, `epistemic-uncertainty`, `conformal-coverage`, `calibrated-posterior`, `refused-excursion`, `authority-gate`, `formal-verification`, `machine-calibration`, `ledger-sharpening`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on frozen inputs, or constructed as an exact rule on demonstrated evidence) or `deferred` (a named confirming step not yet taken against hardware). |

## data/KFE-086_canonical_anchors.csv
The frozen design-point, envelope, uncertainty, verification and burner anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`, `burner`, or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `B_cp`, `Q_lo`, `Q_hi`, `Pfus_lo`, `Pfus_hi`, `H98`, `CI_lo`, `CI_hi`, `Q_exc`, `B_plug`). |
| `value` | string | Frozen public value (e.g. `9.66`, `3.076`, `85.04`, `2.735`, `3.460`, `58.6`, `118.9`, `1.007`, `0.030`, `0.948`, `1.066`, `8.3`, `26.49`, `1.318`). |
| `unit` | string | Unit as written (`MA`, `-`, `MW`, `m`, `T`, `%`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-086_envelope.csv
The mapped validated envelope (anchor KX-L1-A1). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `point` | string | n/a | Point label (`node1`..`node9` grid corners, `design_point`, `ood_query`). |
| `Q` | number | - | Fusion gain coordinate. |
| `P_fus_MW` | number | MW | Fusion power coordinate. |
| `kind` | enum | n/a | `corner` (interior design-closure node), `boundary` (an over-duty corner fixing a mapped extreme), `design` (the frozen design point), `ood` (an example out-of-distribution query). |
| `note` | string | n/a | Plain-language note on the point. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-086_authority_throttle.csv
The out-of-distribution authority-throttle law (anchor KX-L1-A1). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `s` | number | - | Box-referenced out-of-distribution score; s below 1 interior, s equal to 1 at the envelope boundary, s above 1 out-of-distribution. |
| `A_ood` | number | - | Out-of-distribution authority ceiling in zero to one; unity to the throttle onset s0 = 0.6, linear to zero at s = 1, zero beyond. |

## data/KFE-086_h98_posterior.csv
The calibrated confinement posterior (anchor KX-L1-A14). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `H98` | number | - | Confinement quality coordinate. |
| `density` | number | - | Posterior density, peak-normalised (Gaussian, mean 1.007, standard deviation 0.030). |
| `in_95_CI` | integer | - | 1 if the point lies within the 95 percent credible interval [0.948, 1.066], else 0. |

## data/KFE-086_ledger.csv
The nine-device extrapolation-ledger support (anchor KX-L1-A7). The nine-device, breeder-plus-burner structure is
grounded; the per-region support pattern is illustrative of the dense / edge / none classification.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `device` | string | n/a | Device label (`D1`..`D9`). |
| `line` | enum | n/a | `breeder` or `burner`. |
| `weight` | number | - | Device weight in the kernel-weighted case density. |
| `region_interior` | enum | n/a | Support class in the interior operating region (`dense`, `edge`, `none`). |
| `region_edge` | enum | n/a | Support class in the near-boundary region. |
| `region_far` | enum | n/a | Support class in the far / off-envelope region. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-086_vv.csv
The formal verification-and-validation roster (anchor KX-L1-A6). The four classes sum to 19 of 19 anchors PASS.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `class` | string | n/a | Verification class (`MMS`, `GCI`, `Sobol`, `PCMM`). |
| `description` | string | n/a | What the class checks. |
| `anchors_pass` | integer | - | Anchors passed in the class. |
| `anchors_total` | integer | - | Anchors in the class. |
| `gate` | string | n/a | Anchor serial. |

## inputs/KFE-086_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `envelope`, `ood_detector`, `ledger`, `uncertainty`, `verification`, `gate_law`,
`burner`, `magnets`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI.
Generic values (the nine-point grid, the nine-device ledger, the 200-evaluation campaign, the 19/19 verification count,
the 3 percent coverage tolerance and the 1 percent false-positive rate) are too generic for a substring match and are
intentionally omitted from `require_present`.

## figures/KFE-086_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

# Data dictionary, KFE-106

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the frozen baseline.

## data/KFE-106_catalog.csv
The 47-solver backbone by physics domain. One row per domain; the counts sum to 47. Drives Figure 1.

| Column | Type | Description |
|--------|------|-------------|
| `domain` | string | The physics domain, full name. |
| `domain_short` | string | Short domain label used on the figure axis. |
| `representative_codes` | string | Representative community-standard reference codes in the domain. |
| `count` | number | Number of named solvers in the domain (the nine counts sum to 47). |
| `carries_anchor` | enum | `yes` if the domain carries a frozen anchor demonstrated in this paper, `no` for the extended toolchain. |

## data/KFE-106_provenance.csv
The role/version/reference-benchmark triple for the solvers that carry the frozen anchors (the paper's central artifact, Table 1).

| Column | Type | Description |
|--------|------|-------------|
| `solver` | string | The solver name. |
| `role` | enum | `reference`, `surrogate`, or `gate`. |
| `domain` | string | The physics domain or function the solver serves. |
| `version_pin` | string | How the version is pinned in the ledger record (git commit, build environment, data library), abbreviated. |
| `reference_benchmark` | string | The case the solver must reproduce before its number is frozen. |
| `gate` | string | Gate serial, resolves in the register (KFE-001). |

## data/KFE-106_repro_checks.csv
The worked cross-checks that demonstrate the backbone (Table 2).

| Column | Type | Description |
|--------|------|-------------|
| `check` | string | The reproducibility check. |
| `result` | string | The result of the check. |
| `standard` | enum | `byte-reproducible`, `value-reproducible`, `cross-code`, `cross-method`, or `closed-on-model`. |
| `source` | string | Gate serial. |

## data/KFE-106_anchors.csv
The frozen anchors reproduced by the reduced-order surrogate against its references (representative subset of the 19/19; Table 3).

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `burner`. |
| `anchor` | string | The anchor name. |
| `value` | string | The frozen value to the digits carried in the ledger; reference and surrogate coincide. |
| `source` | string | Gate serial. |

## data/KFE-106_mc_convergence.csv
The Monte-Carlo standard-error curve and the two frozen neutronics runs. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `N` | number | histories | Neutron history count (log axis). |
| `std_error` | number | - | Tally standard error at that history count, following the N^-1/2 law anchored so the frozen run at 1.2e8 histories carries 0.004. |
| `kind` | enum | n/a | `curve` (a point on the theory law) or `marker` (a frozen run). |
| `label` | string | n/a | For a marker, its description (the frozen 3-D balance; the CAD-faithful DAGMC chain). |
| `tbr` | number | - | For a marker, the net tritium-breeding ratio that run returned. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-106_agreement.csv
The independent-to-reference ratio for every headline cross-check. Drives Figure 3.

| Column | Type | Description |
|--------|------|-------------|
| `check` | string | The cross-check (which independent path against which reference). |
| `ratio` | number | The ratio of the independent value to the reference value (1.0 = exact reproduction). |
| `metric` | string | The comparison metric (`byte-identical`, `to the digit`, `cross-code`, or `absolute (near-zero QoI)`). |
| `annotation` | string | The reproduced value or the absolute discrepancy for near-zero quantities. |
| `gate` | string | Gate serial. |

## data/KFE-106_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`, `burner`, `backbone`, `turbulence`, `neutronics`, `materials`, or `verification`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `P_fus`, `gamma`, `TBR_cad`, `F_s`). `-` if none. |
| `value` | string | Frozen public value (signs and notation kept as written, e.g. `3.076`, `85.04`, `0.3179`, `-0.2384`, `1.014`, `0.0147`). |
| `unit` | string | Unit as written (`MW`, `MA`, `T`, `m`, `%`, `eV/atom`, `a/c_s`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-106_gates.csv  ·  data/KFE-106_gates.json
The public verification-backbone gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `KX-L1-A6` = formal V&V suite 19/19; `KX-L1-A10` = reduced-order engine 19/19; `BR-L2-A18b` = CGYRO byte-identical; `BR-L1-A5` = frozen OpenMC balance; `BR-L2-A22` = CAD-faithful TBR; `BR-L1-A12` = FreeGS equilibrium; `BR-L2-A9` = two-code DFT; `BR-L2-A1c`/`REG-P13` = negative-triangularity ion/electron-scale suppression; `BR-L1-A4` = global Sobol UQ; `BR-L2-A25` = FESTIM permeation; `BR-L2-A27` = RustBCA erosion; `BU-L1-A1` = burner design-point anchors; `KX-L2-NOP`/`KX-L2-RT` = the two deferred items. |
| `machine` | enum | `breeder`, `burner`, or `cross-cutting`. |
| `layer` | string | Evidence layer: `L1` design-point, `L2` high-fidelity reference analysis. |
| `domain` | string | Result domain. |
| `title` | string | The gate's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched, byte- or value-reproducible) or `deferred` (a staged control-stack feature carried openly in the ledger, not yet an executed anchor run). |

## inputs/KFE-106_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the paper. Grouped `backbone`,
`design_point_breeder`, `design_point_burner`, `turbulence_reference`, `neutronics_reference`, `materials_reference`, `verification_mathematics`,
`equilibrium_reference`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The negative-triangularity value is
written with a Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-106_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

# Data dictionary, KFE-098

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-098_gates.csv  ·  data/KFE-098_gates.json
The public acceptance / resource roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `BR-SX-06`, `BR-QX-02`, `BR-QX-04`, `KX-L3-A3`, `KX-L3-A6`, `KX-L3-A7`, `KX-L1-A21`). `BR` = breeder subsystem; `KX-L3` = cross-machine level-3 (frontier / resource); `KX-L1` = cross-machine reduced-order. |
| `machine` | enum | `breeder` (all anchors here are posed at the Hyperion breeder design point). |
| `domain` | string | Topic (`qubo-encoding`, `fault-tolerant-footprint`, `resource-recomputation`, `resource-boundary`, `classical-baseline`, `exact-solve`, `qaoa-quality`, `verification-wall`, `control-band`, `quantum-rl-gate`, `roadmap`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on frozen inputs) or `deferred` (an acceptance-gated target or dated schedule with a named retirement test). |

## data/KFE-098_canonical_anchors.csv
The frozen design-point and quantum-optimization anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`, `burner` (the distinct product, cited only to keep the magnets separate), or `cross` (quantum-resource anchors). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `P_fus`, `I_p`, `B_cp`, `n_logical`, `N_T`, `N_iter`, `r_p`). `-` if none. |
| `value` | string | Frozen public value (e.g. `3.076`, `85.04`, `9.66`, `16.84`, `23 to 61`, `1.8e18`, `1.2e23`, `0.90 to 0.95`). |
| `unit` | string | Unit as written (`-`, `MW`, `MA`, `m`, `T`, `%`, `logical qubits`, `T-gates`, `oracle calls`, `variables`, `s`, `year`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-098_qubo.csv
The three breeder QUBOs and their fault-tolerant footprint (anchors KX-L3-A3, KX-L3-A6). Drives Figure 1 and the QUBO table. Physical qubits are 2d^2 per logical qubit and are not tabulated.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `problem` | string | n/a | The QUBO (`cadence`, `blanket`, `control`). |
| `scale` | enum | n/a | `design` or `fleet` / `long` (fleet / long-horizon scale). |
| `logical` | string | logical qubits | QAOA logical-qubit count (`23 to 61` design, `125` fleet). |
| `tcount` | string | T-gates | QAOA T-count (`5e3 to 5.5e7` design, `1e5 (heuristic)` fleet). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-098_tgate.csv
The T-gate requirement across formulations (anchors KX-L3-A3, KX-L3-A6). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `formulation` | string | n/a | `design QAOA (p=3)`, `fleet QAOA (heuristic)`, `fleet Grover (provable speedup)`. |
| `t_lo` | number | T-gates | Low end of the T-gate count (5e3, 1e5, 1.2e23). |
| `t_hi` | number | T-gates | High end of the T-gate count (5.5e7, 1e5, 1.2e23). |
| `kind` | enum | n/a | `reach` (within early fault-tolerant reach) or `boundary` (a resource boundary). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-098_walltime.csv
The exact-enumeration wall-time anchors and crossover band (anchor BR-SX-06). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `key` | string | n/a | The named point (`anchor_fast`, `anchor_slow`, `crossover_lo`, `crossover_hi`, `verification_wall`, `fleet`). |
| `n` | number | variables | Problem size at the point (12, 24, 16, 120). |
| `value` | number | s | Wall-clock time where applicable (0.03 at n=12, 292 at n=24; blank for band markers). |
| `unit` | string | n/a | Unit of the point (`s` or `variables`). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-098_resources.csv
The pre-registered quantum-advantage verdict (anchors BR-SX-06, KX-L3-A6). Each row is a frozen measurement, not a projection.

| Column | Type | Description |
|--------|------|-------------|
| `finding` | string | The measurement (classical SA vs QAOA, exact-to-heuristic crossover, QAOA approximation ratio, verification wall, fleet Grover). |
| `value` | string | The frozen value (SA matches/beats to n=120; n=12 to 16 at 0.03 to 292 s; plateaus at 0.90 to 0.95; n=24; 1.8e18 iterations and 1.2e23 T-gates). |
| `meaning` | string | What the measurement establishes. |
| `gate` | string | Anchor serial. |

## data/KFE-098_roadmap.csv
The dated fault-tolerant roadmap for quantum computing in the control stack (anchor KX-L3-A7).

| Column | Type | Description |
|--------|------|-------------|
| `milestone` | string | The milestone (NISQ now; early fault-tolerant window; large fault-tolerant computation; fleet-scale Grover QUBO). |
| `year` | string | The milestone year (2026, 2029, 2035, `never`). |
| `logical` | string | Logical-qubit scale (23 to 61; 11 to 19; 80 to 160; 120). |
| `tcount` | string | T-gate scale (5e3 to 5.5e7; 2e5 to 1.5e6; large; 1.2e23). |
| `status` | string | The milestone's status (classically dominated; benchmark gate opens; post-2035; never practical). |
| `note` | string | Plain-language note. |

## inputs/KFE-098_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `burner_distinct`, `qubo_footprint`, `resource_boundary`, `crossover`, `qaoa`,
`roadmap`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. Generic
values (the depth p=3, the 50-row resource table, the 8 T on-axis field, and generic small integers) are too generic
for a substring match and are intentionally lightly represented in `require_present`.

## figures/KFE-098_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

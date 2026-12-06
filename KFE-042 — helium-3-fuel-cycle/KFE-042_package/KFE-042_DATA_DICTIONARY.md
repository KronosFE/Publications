# Data dictionary, KFE-042

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-042_gates.csv  ·  data/KFE-042_gates.json
The public helium-3 supply-balance gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-OUT-4`). `BR` = breeder; `OUT` an export/output-scale re-run; `CX` a cross-cutting fuel-cycle serial; `ENV-A4-BU` and `KX-...-BU` are burner serials; `EXT` an external literature benchmark. |
| `machine` | enum | `breeder`, `burner`, `shared` (a balance spanning both), or `external` (a cited literature benchmark). |
| `layer` | string | Evidence layer / family (`L1` reduced-order, `OUT` output-scale, `CX` cross-cutting, `EXT` external). |
| `domain` | string | Physics domain (`fuel-cycle`, `equilibrium`, `benchmark`, `timeline`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (a frozen Kronos anchor re-run from frozen inputs and matched) or `estimated` (an external literature benchmark or a schematic sizing, carried openly and not a Kronos result). |

## data/KFE-042_closure.csv
The closure ladder (gate BR-OUT-4). Drives Figure 1 and the fuel-cycle summary table.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `TBR` | number | - | Net tritium-breeding ratio of the breeder unit (1.186, 1.34, 1.80). |
| `supply_kg_yr` | number | kg/yr | Equilibrium decay helium-3 supply per unit; equals the surplus-tritium rate at that TBR. |
| `breeders_per_burner` | integer | - | Breeder units required to feed one burner by tritium decay; the frozen BR-OUT-4 anchor (192 / 105 / 45). |
| `t90_yr` | number | yr | Time to reach ninety percent of equilibrium decay output; a property of the half-life, identical at each TBR. |
| `standing_inventory_kg` | number | kg | Standing tritium bank held at equilibrium, the surplus rate times the mean life. |
| `case` | string | n/a | `threshold`, `mid`, or `aggressive`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-042_supply_demand.csv
The per-unit helium-3 sources and the single-burner demand (gates BR-CX-16, BR-OUT-1, BR-OUT-4, external). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `source` | string | n/a | The source or demand line (for example `breeder in-vessel co-product`, `one burner net makeup demand`). |
| `value_kg_yr` | number | kg/yr | Helium-3 rate, per unit for a source, per full-power year for the burner demand. |
| `kind` | enum | n/a | `source` or `demand`. |
| `gate` | string | n/a | Gate serial, or `external` for a cited-literature benchmark. |
| `note` | string | n/a | Context. |

## data/KFE-042_decay.csv
The decay-reservoir charging-transient marker points (gate BR-OUT-4). Drives Figure 3; the script draws the smooth
curve from the decay constant.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `fraction` | number | - | Fraction of equilibrium decay output (0.50, 0.90, 0.99). |
| `time_yr` | number | yr | Time to reach that fraction (12.3, 40.9, 81.9). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-042_branch.csv
The burner fusion-power branch ledger (gate ENV-A4-BU).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `branch` | string | n/a | Reaction branch (for example `D-3He (main)`, `D-D to He-3 + n`). |
| `power_MW` | number | MW | Branch power; the four branches sum exactly to the total (4298.5 MW). |
| `role` | string | n/a | The branch's role in the helium-3 balance. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-042_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`, `burner`, `shared`, or `external`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `M_net`, `N_bb`, `t90`, `tau`). `-` if none. |
| `value` | string | Frozen public value (ranges, signs and exponents kept as written, e.g. `-0.30`, `1.315e21`, `0.89`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `MeV`, `1/s`, `kg/fpy`, `kg/yr`, `kg`, `yr`, `1/yr`, `%`, `wt-ppb`, `-` for dimensionless). |
| `gate` | string | Gate serial the value resolves to (or `external`). |

## inputs/KFE-042_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `burner_point`, `he3_balance`, `decay_reservoir`, `closure`, `co_product`,
`benchmarks`, `codes`, `honest_items`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline
v2 DOI. The triangularity value is written with a Unicode minus in the paper and is intentionally omitted from
`require_present` to avoid a false ASCII substring miss.

## figures/KFE-042_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

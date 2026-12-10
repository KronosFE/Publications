# Data dictionary, KFE-049

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline.

## data/KFE-049_gates.csv  ·  data/KFE-049_gates.json
The public plasma-material-interaction gate roster. One row per result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A27`). `BR` = breeder; `L1` reduced-order, `L2` high-fidelity; `A#` an analysis serial. `KFE-CF-BR-###` is a compute-feature identifier (the real-time erosion/redeposition tracker). |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`plasma-material-interaction`, `materials`, `design-point`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-049_yields.csv
The three carrying peak yields of the 36-case matrix (gate BR-L2-A27). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `order` | integer | n/a | Ordinal position along the map. |
| `channel` | string | n/a | The ion-on-surface channel. |
| `peak_yield` | number | atoms/ion | Peak physical-sputtering yield for the channel. |
| `corner` | string | n/a | The energy/angle case where the peak occurs. |
| `note` | string | n/a | Context. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-049_thresholds.csv
The analytic sputtering thresholds by target element and incident ion (gate BR-L2-A27). Drives Figure 2 (left).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `target` | string | n/a | Target element (W, Ta, Re, Ti, V). |
| `Es_eV` | number | eV | Surface binding energy. |
| `Eth_D_eV` | number | eV | Analytic sputtering threshold for deuterium. |
| `Eth_T_eV` | number | eV | Analytic sputtering threshold for tritium. |
| `Eth_He_eV` | number | eV | Analytic sputtering threshold for helium. |
| `class` | enum | n/a | `heavy` (W, Ta, Re) or `light` (Ti, V). |

## data/KFE-049_speciation.csv
The alloy per-element partial yields at the peak (gate BR-L2-A27). Drives Figure 2 (right).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `element` | string | n/a | Alloy constituent (Ta, Ti, Re, V, W). |
| `partial_yield` | number | atoms/ion | Partial sputter yield of the constituent at the alloy peak case. |
| `bulk_fraction` | number | n/a | Bulk atomic fraction in Ta32Re26W18Ti14V10. |
| `class` | enum | n/a | `heavy` or `light`. |
| `note` | string | n/a | Context. |

## data/KFE-049_closure.csv
The sheath impact-energy closure and the monolayer-fluence budget (gate BR-L2-A27). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `kind` | enum | n/a | `sheath` (impact energy versus target electron temperature) or `monolayer` (monolayer fluence versus operating yield). |
| `x` | number | eV or atoms/ion | Target electron temperature for a `sheath` row, or operating yield for a `monolayer` row. |
| `y` | number | eV or per m2 | Sheath impact energy E_imp = 2 T_i + 3 Z T_e for a `sheath` row, or monolayer fluence n_ML / Y for a `monolayer` row. |
| `series` | string | n/a | `hydrogenic` (Z = 1) or `helium` (Z = 2) for a `sheath` row; the channel for a `monolayer` row. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-049_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Y_DW`, `Eth_DW`, `n_ML`, `Phi_ML`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `1.1-2.0`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `MW/m2`, `eV`, `atoms/ion`, `m-3`, `m-2`, `-` for dimensionless). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-049_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `sputter_matrix`, `thresholds`, `erosion_budget`, `partial_yields_alloy_peak`,
`provenance`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity
value is written with a Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a
false ASCII substring miss.

## figures/KFE-049_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file(s) the figure is generated from. |

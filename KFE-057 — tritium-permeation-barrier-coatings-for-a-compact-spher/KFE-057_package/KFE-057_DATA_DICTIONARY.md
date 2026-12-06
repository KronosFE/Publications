# Data dictionary, KFE-057

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-057_gates.csv  -  data/KFE-057_gates.json
The public tritium-permeation and wall-chemistry gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A25`, `BR-SX-03`, `HX-16`). `BR` = breeder-platform; `HX` = heat-exchanger / thermofluids. `L1` reduced-order, `L2` high-fidelity, `SX` screen/chemistry, `CX` component thermofluids. |
| `machine` | enum | `breeder` (the Hyperion platform and first-wall anchors) or `cross` (the liquid-metal and barrier chemistry screen, common to the breeder and burner liquid-metal loops). |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `SX`, `HX`, `CX`). |
| `domain` | string | Physics domain (`equilibrium`, `materials-chemistry`, `first-wall-transport`, `inventory`, `barrier`, `fuel-cycle`, `thermofluids`, `first-principles`, `trapping`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an open next-fidelity item, named openly). |

## data/KFE-057_liquids.csv
The three candidate plasma-facing liquids ranked by tritium retention relative to tin (gate BR-SX-03). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `liquid` | string | n/a | The candidate liquid (`tin (Sn)`, `lead-lithium (PbLi)`, `lithium (Li)`). |
| `retention_orders_vs_Sn` | number | decades | Tritium-retention advantage over tin, in decades of equilibrium driving-pressure reduction; larger is better for the fuel cycle. Tin is the baseline at 0; lead-lithium about 2.1; lithium about 6.7. |
| `breakthrough_buffer` | string | n/a | The time before the loop's tritium works through a protected wall (`near-immediate`, `intermediate`, `about 7000 h`). |
| `role` | string | n/a | The verdict role (`rejected`, `coolant/breeder medium`, `selected plasma-facing liquid`). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context (why the liquid is ranked as it is). |

## data/KFE-057_permeation.csv
The FESTIM first-wall permeation and retained inventory for the 0.5 mm W + 2 mm Eurofer97 stack at implanted flux
1e20 per square metre per second (gate BR-L2-A25). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `case` | string | n/a | The thermal case (`operating gradient (800 to 600 K)`, `isothermal 600 K (worst case)`, `isothermal 700 K`, `isothermal 800 K`). |
| `temperature_K` | number | K | Representative wall temperature of the case. |
| `permeation_flux_T_m2_s` | number | T per square metre per second | Steady permeation flux. Diffusion-limited and temperature-independent: 6.00e14 for all three isothermal cases; the operating gradient is 5.16e14. |
| `retained_inventory_T_m2` | number | T per square metre | Retained wall inventory (mobile plus trapped); varies with temperature, hot-wall-favoured. |
| `inventory_label` | string | n/a | The retained inventory in mass-per-area for the two labelled cases (`about 8.8 ug/m2`, `about 0.42 mg/m2`); blank where not labelled on the figure. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context (the mechanism or the bound). |

## data/KFE-057_barriers.csv
The oxide permeation-barrier ladder (gate BR-SX-03) against the standalone fuel-cycle requirement (gate BR-SX-17).
Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `barrier` | string | n/a | The candidate barrier (`Al2O3`, `Er2O3`, `TiC`, `TiN`). |
| `PRF` | number | - | Permeation-reduction factor, the ratio of uncoated to coated flux. The oxides are committed public-canon values (Al2O3 of order 10^3, Er2O3 of order 3x10^2); the TiC and TiN entries are illustrative placements below the oxides, not committed values (see `committed`). |
| `committed` | enum | n/a | `yes` for the measured oxide barriers whose order of magnitude is public canon; `no` for the carbide and nitride, shown only to indicate rank below the oxides (illustrative). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context (the barrier role and whether the value is committed or illustrative). |

## data/KFE-057_divertor.csv
The flowing-lithium film divertor handled heat flux versus film velocity (gate HX-16). Drives Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `film_velocity_m_s` | number | m per second | Flowing-lithium film velocity (2, 5, 10). |
| `handled_heat_flux_MW_m2` | number | MW per square metre | Evaporation-limited handled surface heat flux (2.8, 4.9, 6.7); the limit set by the surface-temperature ceiling. The lithium vapour shield self-limits near 869 C at 8 MW per square metre (gate BR-CX-25). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-057_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` (Hyperion platform and first wall) or `cross` (liquid-metal and barrier chemistry screen). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `J`, `S_W/S_E`, `PRF_Al2O3`). `-` if none. |
| `value` | string | Frozen public value (ranges, signs and exponents kept as written, e.g. `-0.30`, `5.16e14`, `0.00052 to 0.00060`, `-83 to -97`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `mm`, `T/m2/s`, `T/m2`, `g T/m2/fpy`, `orders`, `h`, `kJ/mol`, `%`, `MW/m2`, `C`, `yr`, `-`). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-057_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `first_wall_stack`, `permeation`, `inventory`, `liquid_metal`, `barrier`, `divertor`,
`codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity value
is written with a Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a false ASCII
substring miss.

## figures/KFE-057_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

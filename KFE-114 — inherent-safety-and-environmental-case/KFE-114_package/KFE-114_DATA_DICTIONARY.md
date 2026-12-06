# Data dictionary, KFE-114

Field definitions for every data file in this package. All values are public-canon anchors or quantities computed from them with
the public dose factor, extracted verbatim from the frozen baseline.

## data/KFE-114_gates.csv  ·  data/KFE-114_gates.json
The public safety-and-environment gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR-CX-17` = blanket extraction pool (mobilizable source term); `BR-SX-17` = processing inventory and the required PRF; `BR-L1-A6` = net tritium production; `BR-L2-A25` = first-wall permeation; `BR-L2-A23` = R2S spectrum, activation, decay heat and shutdown dose; `BR-L1-A9` = total decay power; `BR-L1-A10` = flux normalisation; `ENV-A1` = zero direct CO2 and the life-cycle class (open item: BOM inventory); `ENV-A2` = low-activation alloy set (long-lived fraction zero); `ENV-A3` = plasma stored energy; `ENV-A4` = fuel demand; `BR-SX-11` = copper-centrepost consumable; `MV-CX-29` = burner mobile HTO inventory. |
| `machine` | enum | `breeder` (Hyperion) or `burner` (the D-3He tandem-mirror contrast). |
| `layer` | string | Evidence layer: `L1` design-point, `L2` high-fidelity transport-driven analysis, `SX` systems/engineering analysis, `CX` fuel-cycle/inventory analysis, `ENV` environmental/safety analysis. |
| `domain` | string | Result domain (tritium inventory, permeation, R2S activation, decay heat, stored energy, waste set, fuel demand, carbon life cycle, burner contrast). |
| `title` | string | The gate's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a named open item carried openly, for example the bill-of-materials life-cycle inventory). |

## data/KFE-114_inventory.csv
The tritium inventory ledger. One row per pool. Pools marked mobilizable set the accident source term.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `pool` | string | n/a | Compartment (blanket extraction pool, processing in-process inventory, startup charge, burner mobile HTO inventory, daily burn throughput). |
| `mass_g` | number | g | Frozen pool mass (startup charge in grams; ~1.07 kg). |
| `role` | string | n/a | `mobilizable (HTO)`, `mobilizable (mostly HT)`, `bounding pool`, `flux, not inventory`, or the burner contrast. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-114_dose_distance.csv
The committed effective dose versus downwind distance for the three released-HTO source terms under bounding F/2 weather, from the
ground-level Gaussian plume (Briggs open-country coefficients) and the lumped HTO dose factor 8.99e-15 Sv per Bq s/m3. Drives
Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `distance_m` | number | m | Downwind distance on the plume centreline (log grid, 10 m to 100 km). |
| `dose_0p48g_mSv` | number | mSv | Committed effective dose for the 0.48 g release (blanket pool at a 10% release fraction). |
| `dose_4p8g_mSv` | number | mSv | Committed effective dose for the 4.8 g release (blanket pool, fully oxidized) = the design basis. |
| `dose_67p5g_mSv` | number | mSv | Committed effective dose for the 67.5 g release (10% of the processing inventory) = the conservative case. |
| `weather` | string | n/a | Stability class / wind speed pairing (F/2). |

## data/KFE-114_epz.csv
The emergency-planning-zone radius versus released HTO mass, for the 10 mSv evacuation guide and the 1 mSv public reference under
bounding F/2 and typical D/5 weather. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `released_HTO_g` | number | g | Released HTO mass (log grid). |
| `epz10_F2_km` | number | km | EPZ radius at the 10 mSv PAG, bounding F/2 weather. |
| `epz10_D5_km` | number | km | EPZ radius at the 10 mSv PAG, typical D/5 weather. |
| `epz1_F2_km` | number | km | EPZ radius at the 1 mSv public reference, F/2 weather. |
| `epz1_D5_km` | number | km | EPZ radius at the 1 mSv public reference, D/5 weather. |

## data/KFE-114_activation.csv
The post-shutdown specific-activity decay of the first wall and the low-activation alloy set. First-wall anchors (2.64e14 Bq/kg at
shutdown, 7.13e13 at one year, 2.70e7 at 100 years) are frozen; intervening points are a log-linear interpolation, and the alloy-set
trajectory is an illustrative reconstruction pinned to the published regime statements. Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `time_yr` | number | yr | Time after shutdown (log grid, 1 day to ~1000 yr). |
| `first_wall_Bqkg` | number | Bq/kg | First-wall (RAFM/Eurofer-class) specific activity. |
| `hea_set_Bqkg` | number | Bq/kg | Low-activation alloy set specific activity (illustrative to the regime). |
| `regime` | enum | n/a | `intermediate/low` (<10 yr), `low-level` (10-100 yr), or `clearable` (>100 yr). |

## data/KFE-114_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `A_sp`, `m_bl`, `Q_src`, `r_EPZ`, `W_pl`, `I_cfr61`, `J_perm`). |
| `value` | string | Frozen public value (scientific notation and signs kept as written, e.g. `3.56e14`, `4.8`, `1.71e15`, `0.69`, `16.06`, `2.6e-3`, `-0.30`). |
| `unit` | string | Unit as written (`MW`, `MA`, `T`, `m`, `Bq/g`, `g`, `kg`, `Bq`, `km`, `MJ`, `W/kg`, `Bq/kg`, `g/m2/fpy`, `gCO2e/kWh`, `%`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to (`this paper` for the dispersion/dose/EPZ results computed here). |

## inputs/KFE-114_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the paper.
Grouped `design_point`, `burner_contrast`, `tritium_inventory`, `source_term`, `epz`, `walk_away`, `activation`, `permeation`,
`environment`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity value is
written with a Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-114_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

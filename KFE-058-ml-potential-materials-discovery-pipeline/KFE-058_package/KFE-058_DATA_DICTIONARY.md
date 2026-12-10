# Data dictionary, KFE-058

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline. This is the method/pipeline record; the alloy results are in the companion low-activation-alloy records.

## data/KFE-058_gates.csv  ·  data/KFE-058_gates.json
The public materials-discovery-pipeline gate roster. One row (object) per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `KX-L1-A4`, `BR-L2-A9`, `ENV-A2`). `KX`/`BR` lineage; `L1` reduced-order, `L2` high-fidelity (DFT); `SX`/`CX` cross-cutting; `ENV` environmental/activation; a suffix (e.g. `BR-L2-A37a`, `KX-L1-A4-hull`) marks a sub-case or a deferred refinement. |
| `machine` | enum | `breeder` or `cross` (a cross-cutting method or materials result). |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `SX`, `ENV`). |
| `domain` | string | Stage or physics domain (`equilibrium`, `pipeline`, `screen`, `electronic-structure`, `thermodynamics`, `activation`, `method`, `neutronics`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an open refinement or the confirming experimental measurement, named openly). |

## data/KFE-058_canonical_anchors.csv
The frozen design-point and pipeline anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable name of the anchor. |
| `symbol` | string | Symbol used in the paper (e.g. `I_p`, `N_screen`, `phi_tot`). |
| `value` | string/number | The frozen value (ranges written as text, e.g. `0.1 to 0.3`). |
| `unit` | string | Physical unit (`-` for dimensionless). |
| `gate` | string | Gate serial. |

## data/KFE-058_chgnet_screen.csv
The stage-1 CHGNet role ranking by formation-energy proxy (gate BR-L2-A8). Informs the attrition and the surrogate-error
comparison.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `role` | string | n/a | The plasma-facing role of the lead (`blanket`, `divertor`, `first wall`, `DEC electrode`, `Ta/Re-free A37 ...`). |
| `composition` | string | n/a | The candidate composition (e.g. `Ta32Re26W18Ti14V10`). |
| `E_chgnet_eV_atom` | number | eV/atom | CHGNet formation-energy proxy against elemental references (negative = bound on the proxy). |
| `family` | enum | n/a | `primary` (the four primary leads) or `A37` (the tantalum/rhenium-free family). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-058_surrogate_offset.csv
The measured surrogate error (gate BR-L2-A9). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `family` | string | n/a | The screen family (`divertor`, `first wall`, `DEC electrode`, `blanket`). |
| `E_ML_eV_atom` | number | eV/atom | CHGNet formation energy for the family lead. |
| `E_DFT_screen_eV_atom` | number | eV/atom | Screen-grade DFT formation energy for the same lead. |
| `offset_eV_atom` | number | eV/atom | The measured offset E(CHGNet) minus E(DFT); negative means the surrogate is over-bound. |
| `outlier` | enum | n/a | `yes` for the flagged Al-Ti blanket outlier off the BCC manifold, `no` otherwise. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context, including the first-wall/DEC ordering swap. |

## data/KFE-058_dft_confirmed.csv
The seven DFT-confirmed near-neutral leads (gates BR-L2-A35, A32, A34, A31, A37a-c). Drives Figure 2 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `role` | string | n/a | The plasma-facing role (`blanket`, `divertor`, `first wall`, `refractory`, `Ta-free ...`). |
| `composition` | string | n/a | The confirmed single-phase BCC composition (e.g. `Cr1Ta5Ti3V3W4`, `WTaVTi equiatomic`). |
| `E_f_DFT_eV_atom` | number | eV/atom | DFT-confirmed formation energy per atom; near-neutral by design, negative values are enthalpy-stable. |
| `palette` | enum | n/a | `Ta-bearing` or `Ta-free`. |
| `flagship` | enum | n/a | `yes` for the chromium-free WTaVTi equiatomic flagship, `no` otherwise. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-058_activation.csv
The stage-3 activation down-select, clean palette versus dirty references (gate ENV-A2). Drives Figure 3.

| Column | Type | Description |
|--------|------|-------------|
| `material` | string | The alloy family (`clean HEA {W,Ta,V,Ti,Cr}`, `dirty WTaNbMoV`, `dirty TiZrNbMoV`). |
| `class_1yr` / `class_10yr` / `class_100yr` | string | NRC 10CFR61 waste class at 1, 10 and 100 years cooling (`ILW+`, `LLW`, `clearable`). |
| `long_lived_fraction` | number | The long-lived activation fraction (0.0 for the clean palette, 1.0 for the dirty references). |
| `class_level_1yr` / `class_level_10yr` / `class_level_100yr` | integer | Ordinal encoding of the class for plotting (3 = ILW+, 2 = LLW, 1 = very-low, 0 = clearable). |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## data/KFE-058_attrition.csv
The funnel attrition counts (the three stages).

| Column | Type | Description |
|--------|------|-------------|
| `stage` | string | The pipeline stage (`1 screen`, `1 survive`, `2 confirm`, `3 down-select`). |
| `tool` | string | The code applied at that stage. |
| `filter` | string | The acceptance criterion applied. |
| `count` | integer | The number of compositions remaining after the stage. |
| `scale` | string | Qualitative scale (`thousands`, `tens`, `handful`). |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## data/KFE-058_inventory_1yr.csv
The dominant one-year inventory of the clean palette (gate ENV-A2).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `nuclide` | string | n/a | The activation product (e.g. `W-181`, `Ta-182`). |
| `activity_Bq_kg` | number | Bq/kg | Specific activity at one year cooling. |
| `class` | string | n/a | Half-life class (`short/medium-lived`); there is no long-lived tail. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## inputs/KFE-058_public_anchors.json
The frozen public-canon anchor deck used by `scripts/KFE-058_verify_canon.py`. Carries `require_present` (the public
values that must appear in the paper HTML) and the design-point, stage-1, stage-2, stage-3 and reproducibility anchors,
each with its gate serial. No internal values, no compute-environment hardware detail, no IP, no financials.

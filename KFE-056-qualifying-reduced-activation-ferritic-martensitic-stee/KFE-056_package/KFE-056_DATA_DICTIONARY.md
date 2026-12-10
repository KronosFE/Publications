# Data dictionary, KFE-056

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-056_gates.csv  -  data/KFE-056_gates.json
The public RAFM structural-qualification gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-SX-15`, `BR-L1-A13`). `BR` = breeder-platform; `L1` reduced-order, `L2` high-fidelity, `SX` structural/cross-model. |
| `machine` | enum | `breeder` (the Hyperion platform anchors) or `cross` (the qualification models common to the structure). |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `SX`). |
| `domain` | string | Physics domain (`equilibrium`, `irradiation`, `thermal`, `first-principles`, `swelling`, `activation`, `embrittlement`, `qualification`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched), `model` (a model estimate from a published correlation, carried openly as such, not a frozen anchor) or `deferred` (an open next-fidelity or measured-qualification item, named openly). |

## data/KFE-056_thermal.csv
The coolant-selection thermal set (gate BR-SX-15). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `coolant` | string | n/a | The blanket coolant option (`self-cooled lithium`, `helium-cooled (HCPB-style as configured)`). |
| `peak_temp_C` | number | C | Peak RAFM structure temperature from the two-dimensional conjugate heat-transfer solve. |
| `limit_C` | number | C | The RAFM thermal-creep operating limit, approximately 550 C. |
| `margin_C` | number | C | Margin below the creep limit (positive for a pass, negative for a fail). |
| `verdict` | enum | n/a | `pass` or `fail`. |
| `note` | string | n/a | Context (the margin, or the channel-geometry constraint for the helium case). |

## data/KFE-056_swelling.csv
The helium-driven swelling against the concern band (gate BR-L2-A26). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `material` | enum | n/a | `Fe-9Cr structure` or `tungsten armour`. |
| `he_appm_per_fpy` | number | appm/fpy | Transmutant helium generation rate; 226 at the Hyperion first wall. |
| `swelling_pct` | number | percent | Helium-driven volumetric swelling dV/V; 0.017 for Fe-9Cr, 0.024 for tungsten. |
| `method` | string | n/a | The swelling method (`rate theory (0-D van der Waals)` or `lattice kinetic Monte-Carlo`); the two agree to reporting precision. |
| `concern_low_pct` | number | percent | Lower edge of the concern band (1 percent). |
| `concern_high_pct` | number | percent | Upper edge of the concern band (5 percent). |
| `note` | string | n/a | Context (bubble number density and radius, or the two-method agreement). |

## data/KFE-056_dbtt.csv
The modelled DBTT shift versus irradiation temperature (gate BR-SX-15, a model estimate). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `T_irr_C` | number | C | Irradiation temperature. |
| `dbtt_shift_rel` | number | - | Modelled ductile-brittle transition shift relative to its low-temperature saturation; a sigmoidal recovery with knee near 385 C and width about 22 C. At the 516 C operating point the shift is small (about 0.003 of saturation). Illustrative curve shape; the recovery knee and the operating-point conclusion are the frozen content. |
| `regime` | enum | n/a | `saturated`, `onset`, `recovery`, `knee`, or `operating`. |
| `note` | string | n/a | Context (the saturation, the knee, or the operating point). |

## data/KFE-056_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` (Hyperion platform) or `cross` (qualification models). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `B/G`, `dV/V_Fe`, `T_peak_Li`). `-` if none. |
| `value` | string | Frozen public value (ranges, signs and exponents kept as written, e.g. `-0.30`, `1.83 to 2.22`, `0.017`, `2.3e23`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `MW/m2`, `dpa/fpy`, `appm/fpy`, `appm/dpa`, `eV`, `C`, `mm`, `%`, `meV/atom`, `1/m3`, `nm`, `-`). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-056_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `load_set`, `thermal`, `ductility`, `swelling`, `dbtt`, `activation`, `codes`; each
anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity value is written
with a Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a false ASCII substring
miss.

## figures/KFE-056_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

# Data dictionary, KFE-055

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline.

## data/KFE-055_gates.csv  -  data/KFE-055_gates.json
The public tantalum- and rhenium-free alloy-family gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A37`, `BR-L2-A32`). `BR` = breeder-platform; `KX` = cross-cutting screening layer; `L1` reduced-order, `L2` high-fidelity; a trailing letter marks a duty-matched family member (`BR-L2-A37a` divertor, `b` first wall, `c` DEC electrode). |
| `machine` | enum | `breeder` (the Hyperion platform anchors), `burner` (the DEC duty), or `cross` (the composition design, common to breeder and burner roles). |
| `layer` | string | Evidence layer / family (`L1`, `L2`). |
| `domain` | string | Physics domain (`equilibrium`, `irradiation`, `screening`, `first-principles`, `thermodynamics`, `activation`, `cell-size`, `qualification`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an open next-fidelity item, named openly). |

## data/KFE-055_leads.csv
The three Ta-free family members and their Ta-bearing analogues and references (gates BR-L2-A37a/b/c, A31, A32, A34,
A35). Drives Figures 1 and 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `role` | string | n/a | Composition and family (`divertor (Ta-free)`, `first wall (Ta-bearing)`, `equiatomic refractory HEA`, etc.). |
| `duty` | string | n/a | The plasma-facing station (`divertor`, `first wall`, `DEC electrode`, `blanket`, `reference`). |
| `sqs_composition` | string | n/a | The subscripted 16-atom SQS composition (e.g. `Cr2Ti4V4W6`). |
| `E_cell_Ry` | number | Ry | Relaxed 16-atom SQS cell total energy; given for the three Ta-free members, blank for the Ta-bearing reference rows. |
| `Ef_eV_per_atom` | number | eV/atom | DFT formation energy per atom against the common BCC elemental references (Quantum ESPRESSO / PBE, 16-atom SQS cell). Family range -0.015 to +0.021. |
| `VEC` | number | - | Valence-electron concentration from the composition. |
| `dS_mix_over_R` | number | - | Ideal configurational mixing entropy in units of the gas constant R (`-sum x_i ln x_i`). |
| `minusTdS_eV_1000K` | number | eV/atom | The stabilizing entropy term `-T dS_mix` at 1000 K. |
| `dG_mix_eV_per_atom_1000K` | number | eV/atom | Gibbs mixing free energy at 1000 K, `Ef + (-T dS_mix)`; negative for every member. |
| `family` | enum | n/a | `Ta-free` or `Ta-bearing`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context (the duty, the no-penalty margin, or why the reference is carried). |

## data/KFE-055_references.csv
The common BCC elemental references, the chromium cross-check, and the DEC-electrode formation-energy arithmetic
(gate BR-L2-A37).

| Column | Type | Description |
|--------|------|-------------|
| `quantity` | string | Human-readable name of the reference or arithmetic term. |
| `symbol` | string | Symbol as written (`e_W`, `e_Cr`, `sum_n_e`, `E_cell`, `dE`, `Ry_to_eV`). |
| `value` | number | Frozen public value (Ry/atom for the references, Ry for the cell terms). |
| `unit` | string | Unit as written (`Ry/atom`, `Ry`, `eV/Ry`). |
| `gate` | string | Gate serial the value resolves to. |
| `note` | string | Context. |

## data/KFE-055_activation.csv
The illustrative specific-activity decay for the Ta-free family and a Ta-bearing analogue (gate BR-L2-A37). Drives
Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `series` | enum | n/a | `tantalum-free family` or `tantalum-bearing analogue`. |
| `time_yr` | number | years | Time after shutdown (log axis). |
| `specific_activity_rel` | number | - | Specific activity in relative units (log axis). The class boundaries are the intermediate-level / low-level boundary at a relative activity of 100 and the low-level / clearance boundary at 1. The curve shape is illustrative of the qualitative effect, not a computed dose: the tantalum-bearing analogue carries a contact-dose shoulder through the tantalum-182 pathway that the tantalum-free family removes by construction. |
| `note` | string | n/a | Context (the class crossing or the long-lived shoulder). |

## data/KFE-055_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` (Hyperion platform), `burner` (DEC duty), or `cross` (composition design). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `E_f_div_free`, `dS_div`, `e_Cr`). `-` if none. |
| `value` | string | Frozen public value (ranges, signs and exponents kept as written, e.g. `-0.30`, `-0.002`, `+0.015`, `1.321`, `-0.08 to -0.11`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `dpa/fpy`, `appm/fpy`, `appm/dpa`, `eV/atom`, `Ry`, `Ry/atom`, `R`, `eV/Ry`, `d`, `-`). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-055_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `irradiation_environment`, `exclusion_set`, `family`, `analogue_comparison`,
`thermodynamics`, `references`, `screen`, `activation`, `codes`; each anchor carries `value`, `unit`, and `gate`. The
DOI field is the headline v2 DOI. The triangularity value is written with a Unicode minus in the paper and is
intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-055_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

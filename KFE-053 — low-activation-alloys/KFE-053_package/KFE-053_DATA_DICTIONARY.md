# Data dictionary, KFE-053

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline.

## data/KFE-053_gates.csv  -  data/KFE-053_gates.json
The public low-activation refractory-alloy gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A9`, `KX-L1-A4`). `BR` = breeder-platform; `KX` = cross-cutting screening layer; `L1` reduced-order, `L2` high-fidelity; a trailing letter marks a sub-family member (e.g. `BR-L2-A37a`). |
| `machine` | enum | `breeder` (the Hyperion platform anchors) or `cross` (the composition screen, common to breeder and burner roles). |
| `layer` | string | Evidence layer / family (`L1`, `L2`). |
| `domain` | string | Physics domain (`equilibrium`, `irradiation`, `screening`, `first-principles`, `thermodynamics`, `phase-selection`, `activation`, `cell-size`, `qualification`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an open next-fidelity item, named openly). |

## data/KFE-053_leads.csv
The seven DFT-confirmed lead compositions (gates BR-L2-A9/A31/A34/A35/A37). Drives Figures 1 and 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `role` | string | n/a | The structural / plasma-facing role (`refractory HEA (equiatomic)`, `first wall`, `divertor`, `blanket`, `Ta-free divertor`, `Ta-free first wall`, `Ta-free converter`). |
| `sqs_composition` | string | n/a | The subscripted SQS composition (e.g. `Cr1Ta5Ti3V3W4`). |
| `Ef_eV_per_atom` | number | eV/atom | DFT formation energy per atom against BCC elemental references (Quantum ESPRESSO / PBE, coarse 16-atom SQS cell). Near-neutral: `-0.015` to `+0.021`. |
| `VEC` | number | - | Valence-electron concentration from the composition; all leads sit at 4.88 to 5.31, below the 6.87 BCC-to-FCC boundary. |
| `dS_mix_over_R` | number | - | Ideal configurational mixing entropy in units of the gas constant R (`-sum x_i ln x_i`). |
| `dG_mix_eV_per_atom_1000K` | number | eV/atom | Gibbs mixing free energy at 1000 K, `Ef - T dS_mix`; negative for every lead. |
| `family` | enum | n/a | `Ta-bearing` or `Ta-free`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context (the role or why the variant is carried). |

## data/KFE-053_activation.csv
The illustrative specific-activity decay with the frozen class-crossing anchors (gate BR-L2-A37). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `series` | enum | n/a | `entropy-stabilized HEA family` or `Nb/Zr-bearing reference`. |
| `time_yr` | number | years | Time after shutdown (log axis). |
| `specific_activity_rel` | number | - | Specific activity in relative units (log axis). The class boundaries are the intermediate-level / low-level boundary at a relative activity of 100 and the low-level / clearance boundary at 1. The curve shape is illustrative; the class-crossing anchors are frozen: the HEA family crosses ILW to LLW at about ten years and LLW to clearance at about one hundred years, with a long-lived fraction of zero. |
| `note` | string | n/a | Context (the class crossing or the long-lived floor). |

## data/KFE-053_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` (Hyperion platform) or `cross` (composition screen). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `E_f`, `VEC`, `dG_mix`). `-` if none. |
| `value` | string | Frozen public value (ranges, signs and exponents kept as written, e.g. `-0.30`, `+0.015`, `4.88 to 5.31`, `-0.11 to -0.12`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `dpa/fpy`, `appm/fpy`, `appm/dpa`, `eV/atom`, `R`, `compositions`, `-` for dimensionless). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-053_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `irradiation_environment`, `screen`, `formation_energies`, `thermodynamics`,
`phase_selection`, `activation`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the
headline v2 DOI. The triangularity value is written with a Unicode minus in the paper and is intentionally omitted
from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-053_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

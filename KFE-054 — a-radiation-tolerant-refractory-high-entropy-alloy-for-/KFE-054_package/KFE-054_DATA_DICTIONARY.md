# Data dictionary, KFE-054

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-054_gates.csv  ·  data/KFE-054_gates.json
The public radiation-tolerant refractory HEA gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A35`, `BR-SX-01`). `BR` = breeder lineage; `L1` reduced-order, `L2` high-fidelity (DFT); `SX`/`CX` cross-cutting serials; `ENV` environmental/activation; a suffix letter (e.g. `BR-L2-A37a`) marks a sub-case. |
| `machine` | enum | `breeder` or `cross` (a cross-cutting materials result). |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `SX`). |
| `domain` | string | Physics domain (`equilibrium`, `screen`, `thermodynamics`, `electronic-structure`, `verification`, `radiation-damage`, `elasticity`, `activation`, `processing`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an open refinement or the confirming experimental measurement, named openly). |

## data/KFE-054_family.csv
The seven-member refractory HEA family: composition, DFT formation energy, and derived microstructural-stability
descriptors (gates BR-L2-A35, A32, A34, A31, A37a-c). Drives Figure 1 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `role` | string | n/a | The plasma-facing role (`refractory HEA (flagship)`, `divertor`, `first-wall`, `DEC electrode`, `blanket structural`). |
| `composition` | string | n/a | The alloy composition (e.g. `W-Ta-V-Ti equiatomic`, `Cr1Ta5Ti3V3W4`). |
| `dHf_eV_atom` | number | eV/atom | DFT formation energy per atom; near-neutral by design, negative values are enthalpy-stable. |
| `dSmix_Jmol1K1` | number | J/mol/K | Ideal molar configurational entropy. |
| `delta_pct` | number | % | Atomic-size mismatch; below the 6.6% single-solid-solution limit. |
| `VEC` | number | - | Valence-electron concentration; below the 6.87 BCC/FCC boundary. |
| `Omega` | number | - | Entropy-stabilization ratio Tm dSmix / |dHf| at Tm 2,777 K; blank for enthalpy-negative members (Omega not operative). |
| `palette` | enum | n/a | `Ta-bearing` or `Ta-free`. |
| `flagship` | enum | n/a | `yes` for the selected flagship (W-Ta-V-Ti), `no` otherwise. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-054_omega.csv
The entropy-stabilization ratio of the four enthalpy-positive members (gate BR-L2-A35). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `member` | string | n/a | The member label (`flagship`, `first-wall (Ta-bearing)`, `divertor (high-cohesion)`, `blanket structural`). |
| `composition` | string | n/a | The alloy composition. |
| `dHf_eV_atom` | number | eV/atom | DFT formation energy. |
| `Omega` | number | - | Entropy-stabilization ratio at Tm 2,777 K; all exceed the 1.1 single-phase threshold. |
| `Tm_K` | number | K | Melting point used to evaluate Omega. |
| `flagship` | enum | n/a | `yes` / `no`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-054_swelling.csv
The helium-bubble swelling of the alloy basis and a comparator (gate BR-L2-A26). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `material` | string | n/a | `W (flagship basis)`, `Fe-9Cr (comparator)`, or the limit-band edges. |
| `swelling_pct` | number | % | Volumetric swelling; 0.024% (W), 0.017% (Fe-9Cr); 1 and 5 for the limit-band edges. |
| `He_appm_fpy` | number | appm/fpy | Transmutation helium level. |
| `rbar_nm` | number | nm | Mean bubble radius (0.63 nm); blank for the limit-band rows. |
| `Nb_m3` | string | 1/m3 | Bubble number density (2.3e23); blank for the limit-band rows. |
| `selected` | enum | n/a | `yes` for the flagship basis, `no` otherwise. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-054_displacement.csv
NRT displacement production per 15 keV cascade (gate BR-L2-A24).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `material` | string | n/a | `W (flagship basis)` or `Fe (comparator)`. |
| `pka_keV` | number | keV | Primary-knock-on-atom energy. |
| `NRT_displacements` | number | - | NRT displacements per cascade; 52.7 (W), 108.8 (Fe). |
| `relative_to_iron` | number | - | Displacement count relative to iron. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-054_activation.csv
The clean-palette activation ladder against a Nb/Zr/Mo-bearing comparator (gates BR-L1-A10, ENV-A2).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `time_yr` | number | yr | Time after shutdown (1, 10, 100). |
| `clean_palette_class` | string | n/a | Waste class of the clean {W,Ta,V,Ti,Cr} palette (ILW+, LLW, clearable). |
| `comparator_class` | string | n/a | Waste class of a Nb/Zr/Mo-bearing comparator (plateaus at ILW+). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-054_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `dHf`, `Omega`, `VEC`, `nu_W`). `-` if none. |
| `value` | string | Frozen public value (ranges, signs and exponents kept as written, e.g. `-0.30`, `0.003`, `1.83 to 2.22`, `2.3e23`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `eV/atom`, `K`, `J/mol/K`, `%`, `nm`, `1/m3`, `dpa/fpy`, `appm/fpy`, `yr`, `-`). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-054_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `single_phase_stability`, `screen_and_verification`, `radiation_tolerance`,
`ductility_and_activation`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2
DOI. The triangularity value is written with a Unicode minus in the paper and is intentionally omitted from
`require_present` to avoid a false ASCII substring miss, and the flagship formation energy is written with a sign
(+0.003) while `require_present` lists the bare `0.003` substring.

## figures/KFE-054_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |

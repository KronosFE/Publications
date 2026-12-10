# Data dictionary, KFE-121

Field definitions for every data file in this package. The Kronos performance values are public-canon anchors; all nuclear data
are established public values cited to their libraries (see `KFE-121_PROVENANCE.md`).

## data/KFE-121_canonical_anchors.csv
The public canon and public nuclear-data anchors used in the record.

| Column | Type | Description |
|--------|------|-------------|
| `class` | enum | `breeder` (public canon), `nuclear-data` (public library value), or `conceptual` (clearly-labelled estimate). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (`P_fus`, `Q`, `I_p`, `P_n`, `E_n`, `S_n`, `sigma`, `t_half`, `A_sat`, ...). |
| `value` | string | The value (e.g. `85.04`, `3.076`, `14.1`, `6.4`, `2.0`, `12.8`, `9.92`, `11.43`). |
| `unit` | string | Unit as written (`MW`, `-`, `MA`, `MeV`, `b`, `yr`, `d`, `min`, `%`, `GBq per g`, `n/s`). |
| `source` | string | The breeder serial (`BR-*`) or the public library (`TENDL-2021`, `JENDL-4.0`, `ENDF/B`, `NNDC`) or `derived-from-public-canon` / `conceptual-from-public-sigma`. |

## data/KFE-121_xsec.csv
The 226Ra(n,2n)225Ra excitation function (TENDL-2021, JENDL-4.0). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `energy_MeV` | number | MeV | Neutron energy. |
| `sigma_barn` | number | barn | Production cross section at that energy (threshold near 6.4 MeV, broad maximum of order 2 b at 9 to 13 MeV). |
| `marker` | string | n/a | `threshold`, `peak`, `n3n` (the (n,3n) opening), `DT` (14.1 MeV), or blank. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-121_branch.csv
The spectrum fork: the (n,gamma) capture cross section across the full neutron spectrum (a 1/v trend from the 12.8 b thermal
value) alongside the fast (n,2n) cross section. Drives Figure 2 together with the excitation function.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `energy_MeV` | number | MeV | Neutron energy (from a thermal point near 2.5e-8 MeV to 20 MeV). |
| `sigma_n2n_barn` | number | barn | 226Ra(n,2n)225Ra cross section (zero below the 6.4 MeV threshold). |
| `sigma_ngamma_barn` | number | barn | 226Ra(n,gamma)227Ra capture; a schematic 1/v trend from 12.8 b at thermal, for the spectrum comparison. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-121_routes.csv
The public production routes to the two precursors. Drives Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `route` | string | n/a | Route name (`(n2n) fusion`, `Th-229 generator (incumbent)`, `(p,x) spallation`, `(p,2n) cyclotron`, `(gamma n) linac`, `(n-gamma) reactor (for 223Ra)`). |
| `reaction` | string | n/a | The nuclear reaction or decay path. |
| `driver` | string | n/a | The neutron / proton / photon driver. |
| `product` | string | n/a | The product and its purity class. |
| `key_impurity` | string | n/a | The chief isotopic or process impurity liability. |
| `fission_free` | enum | n/a | `yes` or `no`. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-121_decay.csv
The actinium-225 and radium-223 decay chains (NNDC, DDEP). Supports Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `series` | enum | n/a | `Ac-225` or `Ra-223`. |
| `step` | number | n/a | Position in the chain. |
| `nuclide` | string | n/a | The nuclide. |
| `half_life` | number | n/a | Half-life value. |
| `half_life_unit` | enum | n/a | `d`, `h`, `min`, `s`, `ms`, or `us`. |
| `decay_mode` | string | n/a | `alpha`, `beta-minus`, or `branch`. |
| `product` | string | n/a | The decay product. |
| `emits_alpha` | enum | n/a | `yes`, `no`, or `branch`. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-121_yield.csv
The conceptual 225Ra saturation activity against fast-neutron flux (A_sat = N sigma phi). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `flux_n_cm2_s` | number | n cm^-2 s^-1 | Fast-neutron flux at the target (illustrative). |
| `A_sat_GBq_per_g` | number | GBq per g | 225Ra saturation activity per gram of radium-226; a clearly-labelled order-of-magnitude estimate, not a plant capacity. |
| `A_sat_Ci_per_g` | number | Ci per g | The same activity in curie. |
| `buildup_30d_frac` | number | - | Fraction of saturation reached after a 30-day irradiation (225Ra half-life 14.9 d). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-121_gates.csv  ·  data/KFE-121_gates.json
The public results roster. One row per headline point.

| Column | Type | Description |
|--------|------|-------------|
| `ref` | string | The breeder serial (`BR-*`) or the public source (`TENDL-2021 / JENDL-4.0`, `ENDF/B`, `NNDC / DDEP`, `clinical`, `conceptual`). |
| `class` | string | `breeder`, `nuclear-data`, `process`, `estimate`, or `engineering`. |
| `domain` | string | The point's domain (`neutron-source`, `cross-section`, `spectrum-fork`, `decay-chain`, `clinical-use`, `impurity`, `saturation-yield`, `open-items`). |
| `title` | string | The point, in plain language. |
| `verdict` | enum | `reproduced` (established public physics, or follows from public canon) or `deferred` (a clearly-labelled conceptual estimate or a named open item). |

## inputs/KFE-121_public_anchors.json
The public-canon and public-nuclear-data anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper HTML; `design_point` and `nuclear_data` carry the anchors with their serials or library sources; and
`conceptual_estimate` carries the two clearly-labelled order-of-magnitude figures (source strength and saturation activity).

# Data dictionary, KFE-117

Field definitions for every data file in this package. The Kronos performance values are public-canon anchors; all nuclear data
are established public values cited to their libraries (see `KFE-117_PROVENANCE.md`).

## data/KFE-117_canonical_anchors.csv
The public canon and public nuclear-data anchors used in the record.

| Column | Type | Description |
|--------|------|-------------|
| `class` | enum | `breeder` (public canon), `nuclear-data` (public library value), or `conceptual` (clearly-labelled estimate). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (`P_fus`, `Q`, `I_p`, `P_n`, `E_n`, `t_half`, `E_gamma`, `E_beta`, `sigma`, `a`, `A_sat`, ...). |
| `value` | string | The value (e.g. `85.04`, `3.076`, `14.1`, `6.647`, `61.83`, `208.4`, `184.6`, `2090`, `2.4`, `50`, `0.8`). |
| `unit` | string | Unit as written (`MW`, `-`, `MA`, `MeV`, `d`, `h`, `keV`, `%`, `b`, `mb`, `Ci per 100 g`, `n/s`). |
| `source` | string | The breeder serial (`BR-*`) or the public library (`ENDF/B-VIII.0`, `IRDFF-II`, `NNDC/DDEP`, `IUPAC`) or `derived-from-public-canon` / `conceptual-from-public-sigma`. |

## data/KFE-117_xsec.csv
The 67Zn(n,p)67Cu excitation function (ENDF/B-VIII.0, IRDFF-II). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `energy_MeV` | number | MeV | Neutron energy. |
| `sigma_mb` | number | mb | Production cross section at that energy (ENDF/B-VIII.0 MT103; about 44 mb at 14.1 MeV, about 48 mb near 16 to 18 MeV). |
| `marker` | string | n/a | `DT` (14.1 MeV), `peak`, or blank. |
| `note` | string | n/a | Plain-language note (the fission-spectrum average, about 0.9 mb, is a spectrum-averaged value, not a point on this monoenergetic curve). |

## data/KFE-117_routes.csv
The production routes to copper-67 and lutetium-177. Drives Figure 2 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `isotope` | string | n/a | `Cu-67` or `Lu-177`. |
| `route` | string | n/a | Route name (`direct`, `indirect`, `fast (n p)`, `accelerator (p 2p)`, `photonuclear (gamma p)`). |
| `reaction` | string | n/a | The nuclear reaction. |
| `driver` | string | n/a | The neutron / proton / photon driver. |
| `spectrum` | string | n/a | `thermal`, `fast`, `charged-particle`, or `photonuclear`. |
| `sigma` | string | b or mb | Cross-section scale (thermal capture in barn for Lu-177; fast 14 MeV in millibarn for the 67Zn(n,p) route); `-` where a single production cross section is not the relevant measure. |
| `sigma_unit` | enum | n/a | `b` or `mb`. |
| `sigma_kind` | string | n/a | `thermal-capture`, `fast-threshold`, `charged-particle`, or `photonuclear`. |
| `specific_activity` | string | n/a | `no-carrier-added` or `carrier-added`. |
| `fission_free` | enum | n/a | `yes` or `no`. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-117_decay.csv
The lutetium-177, 177mLu, ytterbium-177 and copper-67 decay data (NNDC, DDEP). Supports Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `nuclide` | string | n/a | `Lu-177`, `Lu-177m`, `Yb-177`, `Cu-67`. |
| `half_life` | number | n/a | Half-life value. |
| `half_life_unit` | enum | n/a | `d` or `h`. |
| `decay_mode` | string | n/a | `beta-minus` or `isomeric-transition / beta`. |
| `product` | string | n/a | The decay product (stable daughters Hf-177 and Zn-67). |
| `key_emission_keV` | string | keV | The characteristic emissions (imaging gamma and beta endpoint). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-117_yield.csv
The conceptual copper-67 saturation activity against fast-neutron flux (A_sat = N sigma phi). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `flux_n_cm2_s` | number | n cm^-2 s^-1 | Fast-neutron flux at the target (illustrative). |
| `A_sat_Ci_per_100g` | number | Ci per 100 g | Saturation activity per 100 g of enriched 67Zn; a clearly-labelled order-of-magnitude estimate, not a plant capacity. |
| `buildup_1week_frac` | number | - | Fraction of saturation reached after a one-week irradiation (Cu-67 half-life 61.83 h). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-117_gates.csv  -  data/KFE-117_gates.json
The public results roster. One row per headline point.

| Column | Type | Description |
|--------|------|-------------|
| `ref` | string | The breeder serial (`BR-*`) or the public source (`ENDF/B-VIII.0`, `NNDC / DDEP`, `NNDC / IAEA`, `conceptual`). |
| `class` | string | `breeder`, `nuclear-data`, `process`, `estimate`, `downstream`, or `engineering`. |
| `domain` | string | The point's domain (`neutron-source`, `fast-threshold`, `thermal-capture`, `theranostic-decay`, `blanket-spectrum`, `saturation-yield`, `specific-activity-purity`, `open-items`). |
| `title` | string | The point, in plain language. |
| `verdict` | enum | `reproduced` (established public physics, or follows from public canon) or `deferred` (a clearly-labelled conceptual estimate or a named open item). |

## inputs/KFE-117_public_anchors.json
The public-canon and public-nuclear-data anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper HTML; `design_point` and `nuclear_data` carry the anchors with their serials or library sources; and
`conceptual_estimate` carries the two clearly-labelled order-of-magnitude figures (source strength and copper-67 saturation
activity).

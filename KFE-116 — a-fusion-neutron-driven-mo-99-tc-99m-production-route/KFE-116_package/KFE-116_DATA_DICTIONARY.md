# Data dictionary, KFE-116

Field definitions for every data file in this package. The Kronos performance values are public-canon anchors; all nuclear
data are established public values cited to their libraries (see `KFE-116_PROVENANCE.md`).

## data/KFE-116_canonical_anchors.csv
The public canon and public nuclear-data anchors used in the record.

| Column | Type | Description |
|--------|------|-------------|
| `class` | enum | `breeder` (public canon), `nuclear-data` (public library value), or `conceptual` (clearly-labelled estimate). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (`P_fus`, `Q`, `I_p`, `P_n`, `E_n`, `t_half`, `E_gamma`, `sigma`, `A_sat`, ...). |
| `value` | string | The value (e.g. `85.04`, `3.076`, `14.1`, `65.94`, `6.01`, `140.5`, `1.5`, `0.13`). |
| `unit` | string | Unit as written (`MW`, `-`, `MA`, `MeV`, `h`, `keV`, `%`, `b`, `Ci per 100 g`, `n/s`). |
| `source` | string | The breeder serial (`BR-*`) or the public library (`ENDF/B-VIII.0`, `IRDFF-II`, `NNDC/DDEP`, `IUPAC`) or `derived-from-public-canon` / `conceptual-from-public-sigma`. |

## data/KFE-116_xsec.csv
The 100Mo(n,2n)99Mo excitation function (ENDF/B-VIII.0, IRDFF-II). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `energy_MeV` | number | MeV | Neutron energy. |
| `sigma_barn` | number | barn | Production cross section at that energy (threshold near 8.4 MeV, peak about 1.5 b at 14 to 15 MeV). |
| `marker` | string | n/a | `threshold`, `DT` (14.1 MeV), `peak`, or blank. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-116_routes.csv
The production routes to molybdenum-99 and technetium-99m. Drives Figure 2 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `route` | string | n/a | Route name (`(n2n) fusion`, `(p2n) cyclotron`, `(gamma n) linac`, `(n gamma) reactor`, `fission (incumbent)`). |
| `reaction` | string | n/a | The nuclear reaction. |
| `driver` | string | n/a | The neutron / photon / proton driver. |
| `spectrum_peak_MeV` | string | MeV | Energy of the production peak (`thermal` for reactor routes). |
| `peak_sigma_mb` | string | mb | Peak production cross section in millibarn; `-` for fission (a yield-based mechanism). |
| `specific_activity` | string | n/a | `no-carrier-added`, `carrier-added`, or `direct Tc-99m`. |
| `fission_free` | enum | n/a | `yes` or `no`. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-116_decay.csv
The molybdenum-99 to technetium-99m to technetium-99 decay chain (NNDC, DDEP). Supports Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `nuclide` | string | n/a | `Mo-99`, `Tc-99m`, `Tc-99`. |
| `half_life` | number | n/a | Half-life value. |
| `half_life_unit` | enum | n/a | `h` or `yr`. |
| `decay_mode` | string | n/a | `beta-minus` or `isomeric-transition`. |
| `product` | string | n/a | The decay product. |
| `key_emission_keV` | string | keV | The characteristic emission (140.5 keV for Tc-99m). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-116_yield.csv
The conceptual saturation activity against fast-neutron flux (A_sat = N sigma phi). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `flux_n_cm2_s` | number | n cm^-2 s^-1 | Fast-neutron flux at the target (illustrative). |
| `A_sat_Ci_per_100g` | number | Ci per 100 g | Saturation activity per 100 g of enriched 100Mo; a clearly-labelled order-of-magnitude estimate, not a plant capacity. |
| `buildup_1week_frac` | number | - | Fraction of saturation reached after a one-week irradiation (Mo-99 half-life 65.94 h). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-116_gates.csv  ·  data/KFE-116_gates.json
The public results roster. One row per headline point.

| Column | Type | Description |
|--------|------|-------------|
| `ref` | string | The breeder serial (`BR-*`) or the public source (`ENDF/B-VIII.0`, `NNDC / DDEP`, `NAS / IAEA`, `conceptual`). |
| `class` | string | `breeder`, `nuclear-data`, `process`, `estimate`, `downstream`, or `engineering`. |
| `domain` | string | The point's domain (`neutron-source`, `cross-section`, `decay-chain`, `fission-free`, `spectrum-advantage`, `saturation-yield`, `specific-activity`, `open-items`). |
| `title` | string | The point, in plain language. |
| `verdict` | enum | `reproduced` (established public physics, or follows from public canon) or `deferred` (a clearly-labelled conceptual estimate or a named open item). |

## inputs/KFE-116_public_anchors.json
The public-canon and public-nuclear-data anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper HTML; `design_point` and `nuclear_data` carry the anchors with their serials or library sources; and
`conceptual_estimate` carries the two clearly-labelled order-of-magnitude figures (source strength and saturation activity).

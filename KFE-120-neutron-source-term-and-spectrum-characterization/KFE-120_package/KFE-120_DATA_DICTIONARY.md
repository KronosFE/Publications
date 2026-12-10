# Data dictionary, KFE-120

Field definitions for every data file in this package. The Kronos performance values are public-canon anchors; the spectral
and reaction physics are established public values cited to their sources (see `KFE-120_PROVENANCE.md`).

## data/KFE-120_canonical_anchors.csv
The public canon and public-physics anchors used in the record.

| Column | Type | Description |
|--------|------|-------------|
| `class` | enum | `breeder` (public canon), `source-physics` (DT kinematics / Brysk), `nuclear-data` (public library value), or `conceptual` (clearly-labelled estimate). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (`P_fus`, `Q`, `I_p`, `P_n`, `E_n`, `Q_DT`, `E_alpha`, `f_n`, `c_FWHM`, `E_th`, `S`, `f_peak`). |
| `value` | string | The value (e.g. `85.04`, `3.076`, `14.1`, `17.59`, `3.5`, `0.800`, `177`). |
| `unit` | string | Unit as written (`MW`, `-`, `MA`, `MeV`, `keV per root-keV`, `n/s`). |
| `source` | string | The breeder serial (`BR-*`), `DT-kinematics`, `Brysk-1973`, a public library (`ENDF/B-VIII.0`, `IRDFF-II`, `FENDL`), or `derived-from-public-canon` / `conceptual-from-public-physics`. |

## data/KFE-120_spectrum.csv
A representative in-vessel DT fusion spectrum and the fission (Watt) birth spectrum, as flux per unit lethargy. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `energy_MeV` | number | MeV | Neutron energy. |
| `fusion_per_lethargy` | number | normalized | Representative DT in-vessel flux per unit lethargy (peak at 14.1 MeV set to 1.0). A clearly-labelled representative shape, not a measured Kronos flux. |
| `fission_per_lethargy` | number or blank | normalized | Fission (Watt) birth spectrum per unit lethargy, normalized to its own peak near 1.5 MeV; blank below about 0.05 MeV (the birth spectrum is negligible there). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-120_reactions.csv
The neutron-induced reaction channels and the energy window each occupies. Drives Figure 3 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | Reaction channel (`(n gamma)`, `(n p) / (n alpha)`, `(n 2n)`, `(n 3n)`). |
| `example` | string | n/a | A representative example reaction. |
| `window_start_MeV` | number | MeV | Low-energy end of the channel's dominant window (thermal energy 2.5e-8 for capture). |
| `window_end_MeV` | number | MeV | High-energy end of the window shown. |
| `peak_region_MeV` | string | MeV | Where the channel is strongest (`thermal`, or an MeV range). |
| `driven_by` | string | n/a | The source spectrum that drives it (`reactor and moderated fusion`, `fast reactor and fusion`, `DT fusion source`). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-120_position.csv
A conceptual, illustrative trend of in-vessel flux fractions with irradiation position. Drives Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `region` | string | n/a | Irradiation position, from `first wall / near source` to `behind moderator`. |
| `order` | number | n/a | 1 to 5, the depth order for plotting. |
| `frac_14MeV_peak` | number | - | Illustrative fraction of flux in the uncollided 14 MeV peak. |
| `frac_fast` | number | - | Illustrative fraction in the fast shoulder (0.1 to 10 MeV). |
| `frac_epi_thermal` | number | - | Illustrative fraction in the epithermal and thermal region. The three fractions sum to 1. |
| `mean_energy_MeV_illustrative` | number | MeV | Illustrative flux-averaged mean energy (conceptual, not a measured value). |
| `best_channels` | string | n/a | The reaction channel best suited to that position. |
| `note` | string | n/a | Plain-language note. These fractions are a clearly-labelled conceptual trend, not an absolute position-flux map. |

## data/KFE-120_broadening.csv
The Brysk (1973) birth-line width against ion temperature. Drives Figure 1, the birth-line figure (exported from the paper's inline SVG).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `T_i_keV` | number | keV | Ion temperature. |
| `FWHM_keV` | number | keV | Full width at half maximum of the 14.1 MeV birth line, equal to about 177 times the square root of the ion temperature in keV. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-120_gates.csv  ·  data/KFE-120_gates.json
The public results roster. One row per headline point.

| Column | Type | Description |
|--------|------|-------------|
| `ref` | string | The breeder serial (`BR-*`) or the public source (`DT-kinematics`, `Brysk-1973`, `ENDF/B-VIII.0 / FENDL`, `transport`, `conceptual`). |
| `class` | string | `breeder`, `nuclear-data`, `estimate`, or `engineering`. |
| `domain` | string | The point's domain (`source-strength`, `source-energy`, `birth-spectrum`, `in-vessel-spectrum`, `reaction-windows`, `spectral-tailoring`, `representative-spectrum`, `open-items`). |
| `title` | string | The point, in plain language. |
| `verdict` | enum | `reproduced` (established public physics, or follows from public canon) or `deferred` (a clearly-labelled representative / conceptual estimate or a named open item). |

## inputs/KFE-120_public_anchors.json
The public-canon and public-physics anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper HTML; `design_point` and `source_physics` carry the anchors with their serials or sources; `reaction_windows`
carries the channel thresholds; and `conceptual_estimate` carries the clearly-labelled representative / order-of-magnitude
figures (the source strength, the in-vessel spectrum, and the position trend).

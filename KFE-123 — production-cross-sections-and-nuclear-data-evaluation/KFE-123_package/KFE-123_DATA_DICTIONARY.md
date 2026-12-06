# Data dictionary, KFE-123

Field definitions for every data file in this package. The Kronos performance values are public-canon anchors; every fast-channel
cross section is ENDF/B-VIII.0 evaluated data read from the official NNDC files, and the thermal capture values are quoted (see
`KFE-123_PROVENANCE.md`).

## data/KFE-123_canonical_anchors.csv
The public canon and public evaluated-data anchors used in the record.

| Column | Type | Description |
|--------|------|-------------|
| `class` | enum | `breeder` (public canon) or `nuclear-data` (ENDF/B-VIII.0 value, or a quoted thermal value). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (`P_fus`, `Q`, `I_p`, `P_n`, `E_n`, `delta`, `sigma`). |
| `value` | string | The value (e.g. `85.04`, `3.076`, `14.1`, `1.49`, `0.343`, `0.121`, `0.0439`, `0.13`). |
| `unit` | string | Unit as written (`MW`, `-`, `MA`, `MeV`, `b`). |
| `source` | string | The breeder serial (`BR-*`), or `ENDF/B-VIII.0 MF3 MT..` for the fast channels, or the quoted source for a thermal value. |

## data/KFE-123_channels.csv
The production channels on the fusion-neutron spectrum. The master channel table (Table 1).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `reaction` | string | n/a | The production reaction (e.g. `100Mo(n2n)99Mo`). |
| `family` | enum | n/a | `(n2n)`, `(np)`, `(n-gamma)`, or `(n-alpha)`. |
| `product` | string | n/a | The product radionuclide and application note. |
| `application` | string | n/a | Clinical or industrial use. |
| `sigma_ref` | string | n/a | The reference energy (`14.1 MeV` for fast channels, `thermal` for capture). |
| `sigma_value` | number | mb | Fast channels: ENDF/B-VIII.0 pointwise cross section at 14.1 MeV. Thermal rows: quoted thermal value, not re-derived. |
| `sigma_unit` | enum | n/a | `mb`. |
| `spectrum` | enum | n/a | `fast` or `thermal`. |
| `library_spread_pct` | string | n/a | `pending intercomparison`: no cross-library spread is reported in this edition. |
| `verdict` | string | n/a | `pending intercomparison` (fast channels) or `quoted thermal value; not re-derived in this rebuild` (thermal rows). |
| `libraries` | string | n/a | The library the value was read from (`ENDF/B-VIII.0`), or `quoted, not re-derived`. |
| `sources` | string | n/a | The ENDF/B-VIII.0 file and MT read, or the quoted source. |

## data/KFE-123_xsec_n2n_Mo100.csv
The 100Mo(n,2n)99Mo excitation function from ENDF/B-VIII.0, MF3 MT16 (`n-042_Mo_100.endf`), 1 to 20 MeV in 0.5 MeV steps. Drives
Figure 1. Lines starting with `#` are the header (source, MT, units).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `energy_MeV` | number | MeV | Neutron energy. |
| `ENDF_B_VIII_0_mb` | number | mb | Evaluated cross section, ENDF/B-VIII.0. |

## data/KFE-123_xsec_np_Zn67.csv
The 67Zn(n,p)67Cu excitation function from ENDF/B-VIII.0, MF3 MT103 (`n-030_Zn_067.endf`), 1 to 20 MeV in 0.5 MeV steps. Drives
Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `energy_MeV` | number | MeV | Neutron energy. |
| `ENDF_B_VIII_0_mb` | number | mb | Evaluated cross section, ENDF/B-VIII.0. |

## data/KFE-123_sigma_14MeV.csv
The ENDF/B-VIII.0 cross section of the eight fast production and reference channels at the DT line. Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `reaction` | string | n/a | The reaction (e.g. `100Mo(n2n)99Mo`). |
| `product` | string | n/a | The product radionuclide, or `standard (reference)`. |
| `family` | enum | n/a | `(n2n)`, `(np)`, or `(n-alpha)`. |
| `MT` | integer | n/a | ENDF reaction number read (16, 103, 107). |
| `endf_file` | string | n/a | The ENDF/B-VIII.0 neutron file read. |
| `sigma_14p1_mb` | number | mb | Pointwise cross section at 14.1 MeV. |
| `sigma_DT_avg_mb` | number | mb | Average over a Gaussian DT line centred at 14.1 MeV, FWHM 0.25 MeV. |

## data/KFE-123_gates.csv  ·  data/KFE-123_gates.json
The public results roster. One row per headline point.

| Column | Type | Description |
|--------|------|-------------|
| `ref` | string | The breeder serial (`BR-*`) or the public source (`public-libraries`, `IRDFF-II`, `EXFOR`, ...). |
| `class` | string | `breeder`, `nuclear-data`, `method`, or `finding`. |
| `domain` | string | The point's domain (`neutron-source`, `evaluated-cross-sections`, `spectrum-averaging`, `library-intercomparison`, `benchmarking`, `copper-67`, `thermal-caveat`). |
| `title` | string | The point, in plain language. |
| `verdict` | enum | `reproduced` (read from ENDF/B-VIII.0 or follows from public canon, carried out here) or `deferred` (a step not yet performed, an honest weak point, or a caveat). |

## inputs/KFE-123_public_anchors.json
The public-canon and public-evaluated-data anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper HTML (public canon, the five evaluated-library names, EXFOR, and the key ENDF/B-VIII.0 cross-section
anchors); `design_point` carries the breeder anchors with their serials; `public_libraries` lists the evaluated libraries with
their citations; `evaluated_cross_sections_14MeV` carries the ENDF/B-VIII.0 values at 14.1 MeV (pointwise and DT-line average,
with MT and file); and `thermal_capture_channels` carries the quoted thermal values.

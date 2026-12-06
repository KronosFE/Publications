# Provenance & validation, KFE-120

## Source of the numbers
This is an **original** record, not a re-run of a frozen simulation, so its numbers come from three clearly separated places,
and the record keeps them separate throughout.

**Public canon (Kronos performance).** The breeder performance values are frozen public-canon anchors, carried verbatim from
the Kronos public freeze with their serials attached: fusion power 85.04 MW and gain Q 3.076 and plasma current 9.66 MA
(BR-L1-A1); neutron power 67.79 MW, about 0.800 of the fusion power, carried by 14.1 MeV DT neutrons (BR-OUT-3); and the
negative triangularity -0.30 (BR-L1-A7). The serials resolve in the Physics De-Risking Register (KFE-001).

**Established public physics.** All of the source and spectral physics is established public physics, cited to its source:
- DT reaction kinematics: deuterium to tritium fusion releases 17.59 MeV, shared as a 3.5 MeV alpha and a 14.1 MeV neutron, so
  the neutron carries 14.1 / 17.59 about 0.800 of the fusion power.
- Birth-line broadening: the 14.1 MeV line is Doppler-broadened to an approximately Gaussian peak whose full width at half
  maximum is about 177 times the square root of the ion temperature in keV (Brysk 1973); of order 0.5 to 0.8 MeV for an ion
  temperature of order 10 to 20 keV. A general DT-fusion relation, not a Kronos operating point.
- In-vessel spectrum: a single 14.1 MeV birth line develops, through elastic and inelastic scattering and (n,2n) multiplication,
  into a sharp 14 MeV peak, an inelastic and elastic shoulder, a 1/E slowing-down tail and a thermal component (standard neutron
  transport; the spectral shape is representative, not a measured Kronos flux).
- Reaction windows: (n,gamma) capture is exothermic and thermal; (n,p) and (n,alpha) thresholds are of order 1 to 5 MeV; the
  (n,2n) threshold is about 8 to 11 MeV with a peak at 13 to 15 MeV on the DT line; the (n,3n) threshold is about 11 to 15 MeV
  (ENDF/B-VIII.0, the IRDFF-II dosimetry library, and the FENDL fusion library).
- Fission comparison: the fission (Watt) birth spectrum peaks near 1.5 MeV and is negligible above about 10 MeV.

**Conceptual estimates (clearly labelled, derived from public data).** Three figures are clearly-labelled estimates and are
marked as such wherever they appear:
- Source strength: dividing the public fusion power 85.04 MW by the 17.59 MeV released per DT reaction gives of order 3e19
  neutrons per second at 14.1 MeV.
- The in-vessel spectrum (data/KFE-120_spectrum.csv) and the birth-line widths (data/KFE-120_broadening.csv) are representative
  shapes drawn to show the structure a target would see.
- The position trend (data/KFE-120_position.csv) is a conceptual, illustrative set of flux fractions showing the monotonic
  softening of the spectrum with depth, not an absolute position-flux map.

Neither the source strength nor the spectra are a measured Kronos flux, and none is a statement of absolute in-vessel flux
magnitude, target-station capacity, or facility output, which depend on the detailed geometry and materials and are
programme-level quantities outside this public-baseline record.

## How the evidence was produced
This record stands on the public nuclear-data and transport stack, married to the Kronos code family (KODEX).

| Domain | Code / library | Role |
|--------|----------------|------|
| Source term and kinematics | DT reaction kinematics | the 14.1 MeV birth energy and the 0.800 neutron power fraction |
| Birth-line broadening | Brysk (1973) | the Doppler width of the 14.1 MeV line versus ion temperature |
| Reaction thresholds and cross sections | ENDF/B-VIII.0, IRDFF-II, FENDL | the (n,gamma), (n,p), (n,alpha), (n,2n) and (n,3n) windows |
| Neutron transport | OpenMC with DAGMC | the in-vessel spectral shape at a conceptual target station |
| Spectrum unfolding | IRDFF-II activation foils | the standard way an in-vessel spectrum is characterized experimentally |
| Kronos families | KISO (isotope), KBREED (breeding) | drive the public engines; published at github.com/KronosFE/kronos-ml |

The figures in this package are regenerated analytically from the public data by `scripts/KFE-120_make_figures.py`; the
representative spectrum, the reaction-window map and the conceptual position trend read directly from the CSVs in `data/`.

## Validation standard
Two explicit tiers, never conflated:
- **Established**: public canon, or textbook public physics cited to its source (the 14.1 MeV source strength from 85.04 MW;
  the DT energy split; the Brysk broadening relation; the in-vessel spectrum structure; the evaluated reaction thresholds).
- **Honest finding**: a clearly-labelled representative or conceptual estimate (the in-vessel spectrum shape, the position
  trend), or a named open item (target-station placement, heat removal). None of these is a measured Kronos result.

## The honest gate
1. **No measured Kronos flux.** Every spectrum-relevant number is public physics or an analytic order-of-magnitude estimate
   from public physics. No absolute in-vessel neutron flux or measured spectrum for any Kronos machine is reported.
2. **Representative spectra.** The in-vessel spectrum, the birth-line widths and the position trend are representative shapes
   from public transport physics and the evaluated libraries, drawn to show the structure a target would see, not a plant map.
3. **Conceptual target engineering.** Choosing where to place a target for a wanted spectrum, removing the heat deposited in it
   under a high fast flux, and shielding the station are real engineering tasks addressed here only at a conceptual level.

## Firewall (public-safe by construction)
This package is a public, public-baseline record. It contains no financials, no supply-chain or procurement specifics, no
intellectual-property framing, and no legal or review meta. Compute and facility descriptions are kept qualitative. The
breeder (Hyperion) is named by function as a 14.1 MeV neutron source with a fuel mission and no net-electricity claim;
isotope production is a co-product of its neutron economy, never a power or revenue claim. Absolute flux magnitude, production
capacity, economics and siting are programme-level matters outside this deposit.

`scripts/KFE-120_verify_canon.py` asserts the public canon and physics anchors are present in the paper and that the
competing-interests line is exact.

## Record history
Original record, first published in the December 2026 Edition. It has no prior version and supersedes nothing. Built to the
Dec 2026 Edition template: branded hero, visual abstract, banded-pill results scorecard, dark/light, print-clean, table of
contents, page-per-section PDF, DataCite interlinks, KODEX married in, and this reproducibility package.

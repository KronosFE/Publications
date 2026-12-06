# Provenance & validation, KFE-121

## Source of the numbers
This is an **original** record, not a re-run of a frozen simulation, so its numbers come from two clearly separated places, and
the record keeps them separate throughout.

**Public canon (Kronos performance).** The breeder performance values are frozen public-canon anchors, carried verbatim from the
Kronos public freeze with their serials attached: fusion power 85.04 MW and gain Q 3.076 and plasma current 9.66 MA (BR-L1-A1);
neutron power 67.79 MW, about 0.800 of the fusion power, carried by 14.1 MeV DT neutrons (BR-OUT-3); and the negative
triangularity -0.30 (BR-L1-A7). The serials resolve in the Physics De-Risking Register (KFE-001).

**Public nuclear data.** All of the nuclear physics is established public data, cited to its library:
- 226Ra(n,2n)225Ra excitation function: threshold near 6.4 MeV (the neutron separation energy of radium-226), a broad maximum of
  order 2 b between 9 and 13 MeV, with the (n,3n) channel opening near 11.4 MeV (the TENDL-2021 and JENDL-4.0 evaluations; the
  evaluations differ on the exact value near 14 MeV, with JENDL-4.0 falling more steeply above the (n,3n) threshold).
- 226Ra(n,gamma)227Ra thermal capture: about 12.8 b, resonance integral about 281.9 b (ENDF/B evaluated).
- Decay data: radium-226 1600 yr; radium-225 14.9 d beta-minus to actinium-225; radium-227 42.2 min to actinium-227;
  actinium-225 9.92 d with four net alpha particles through francium-221, astatine-217 and bismuth-213 (45.6 min) to
  quasi-stable bismuth-209; actinium-227 21.77 yr; thorium-227 18.70 d alpha to radium-223; radium-223 11.43 d with four net
  alpha particles and about 95.3% of the energy as alpha, through radon-219, polonium-215, lead-211, bismuth-211 and
  thallium-207 to stable lead-207 (NNDC, DDEP / BIPM-5).

**Conceptual estimates (clearly labelled, derived from public data).** Two figures are order-of-magnitude estimates and are
labelled as such wherever they appear:
- Source strength: dividing the public fusion power 85.04 MW by the 17.59 MeV released per DT reaction gives of order 3e19
  neutrons per second at 14.1 MeV.
- Saturation activity: A_sat = N sigma phi with N about 2.7e21 atoms per gram of radium-226, sigma about 1.5 b, and an
  illustrative fast flux of order 1e14 n per square centimetre per second gives a 225Ra saturation activity of order 400 GBq per
  gram (about 11 Ci), scaling linearly with flux.

Neither estimate is a measured Kronos yield, and neither is a statement of plant production capacity, which depends on the
target-station design, the radium inventory that can be handled safely, the duty cycle and the processing throughput, all of
which are programme-level quantities outside this public-baseline record.

## How the evidence was produced
This record stands on the public nuclear-data and transport stack, married to the Kronos code family (KODEX).

| Domain | Code / library | Role |
|--------|----------------|------|
| Reaction cross sections | ENDF/B, TENDL-2021, JENDL-4.0 | the 226Ra(n,2n) and 226Ra(n,gamma) data |
| Decay data | NNDC, DDEP (BIPM-5) | half-lives, branchings, alpha yields |
| Neutron transport | OpenMC with DAGMC | the fast-neutron field at a conceptual target station |
| Activation / build-up | FISPACT-II | the radium-225 build-up and decay |
| Kronos families | KISO (isotope), KBREED (breeding) | drive the public engines; published at github.com/KronosFE/kronos-ml |

The figures in this package are regenerated analytically from the public data by `scripts/KFE-121_make_figures.py`; the
excitation function, the spectrum fork and the conceptual saturation-yield line read directly from the CSVs in `data/`.

## Validation standard
Two explicit tiers, never conflated:
- **Established**: textbook public nuclear data, cited to its library, or a figure that follows directly from public canon (the
  14.1 MeV source strength from 85.04 MW; the (n,2n) threshold and cross section; the spectrum fork; the decay chains; the
  clinical use).
- **Honest finding**: a clearly-labelled conceptual estimate (the saturation activity), or a real limitation carried openly (the
  actinium-227 isotopic impurity; the radium targetry and separations). None of these is a measured Kronos result.

## The honest gate
1. **No measured Kronos yield.** Every production-relevant number is public physics or an analytic order-of-magnitude estimate
   from public physics. No actinium-225 or radium-223 production rate for any Kronos machine is measured or claimed.
2. **Actinium-227 isotopic impurity.** The (n,2n) route co-makes actinium-227 (21.77 yr) through the capture branch; it is the
   same element and cannot be separated chemically. A hard 14 MeV spectrum favours (n,2n) over capture and so suppresses it, but
   does not remove it; radium-226 also has a non-negligible fast-fission cross section above about 1 MeV. A radiological-purity
   specification is the right way to judge any version of the route.
3. **Radium targetry and separations.** Radium-226 is an intensely radioactive 1600 yr alpha emitter with a gaseous radon-222
   daughter, so target containment, heat removal, the actinium-from-radium and generator separations, and 226Ra recovery are
   conceptual engineering items. The radium-223 capture branch prefers a moderated field, where a bare fast source has no special
   advantage.

## Firewall (public-safe by construction)
This package is a public, public-baseline record. It contains no financials, no supply-chain or procurement specifics, no
intellectual-property framing, and no legal or review meta. Compute and facility descriptions are kept qualitative. The breeder
(Hyperion) is named by function as a 14.1 MeV neutron source with a fuel mission and no net-electricity claim; precursor
production is a co-product of its neutron economy, never a power or revenue claim. Absolute production capacity, economics and
siting are programme-level matters outside this deposit.

`scripts/KFE-121_verify_canon.py` asserts the public canon and nuclear-data anchors are present in the paper and that the
competing-interests line is exact.

## Record history
Original record, first published in the December 2026 Edition. It has no prior version and supersedes nothing. Built to the Dec
2026 Edition template: branded hero, visual abstract, banded-pill results scorecard, dark/light, print-clean, table of contents,
page-per-section PDF, DataCite interlinks, KODEX married in, and this reproducibility package.

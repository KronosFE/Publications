# Provenance & validation, KFE-122

## Source of the numbers
This is an **original** record, not a re-run of a frozen simulation, so its numbers come from two clearly separated places,
and the record keeps them separate throughout.

**Public canon (Kronos performance).** The breeder performance values are frozen public-canon anchors, carried verbatim from
the Kronos public freeze with their serials attached: fusion power 85.04 MW and gain Q 3.076 and plasma current 9.66 MA
(BR-L1-A1); neutron power 67.79 MW, about 0.800 of the fusion power, carried by 14.1 MeV DT neutrons (BR-OUT-3); and the
negative triangularity -0.30 (BR-L1-A7). The serials resolve in the Physics De-Risking Register (KFE-001).

**Public nuclear data.** All of the nuclear physics is established public data, cited to its library:
- 59Co(n,gamma)60Co capture: thermal (2200 m/s) cross section about 37.2 b and resonance integral about 74 b (Atlas of
  Neutron Resonances; ENDF/B-VIII.0), falling roughly as 1/v to of order 1 mb at 14 MeV (ENDF/B-VIII.0).
- 59Co(n,2n)58Co: threshold near 10.6 MeV, the parasitic fast channel that makes the 70.9-day contaminant cobalt-58
  (ENDF/B-VIII.0, IRDFF-II).
- Decay data: cobalt-60 half-life 5.2714 yr, beta endpoint about 0.318 MeV, and the two-gamma cascade at 1.173 and 1.332 MeV
  (about 100 percent each) to stable nickel-60 (NNDC, DDEP / BIPM-5).
- Carrier-free specific activity of cobalt-60: about 1130 Ci/g (41.8 TBq/g), computed from the decay constant and the atomic
  mass; a theoretical ceiling, not reached in practice.
- Related industrial capture reactions: 191Ir(n,gamma)192Ir about 954 b (NNDC, ENDF/B-VIII.0), 169Tm(n,gamma)170Tm about
  105 b, 74Se(n,gamma)75Se about 52 b; caesium-137 is a fission product with no capture route.
- Cobalt isotopic abundance: 100 percent 59Co, monoisotopic (IUPAC).

**Conceptual estimates (clearly labelled, derived from public data).** Two figures are order-of-magnitude estimates and are
labelled as such wherever they appear:
- Source strength: dividing the public fusion power 85.04 MW by the 17.59 MeV released per DT reaction gives of order 3e19
  neutrons per second at 14.1 MeV.
- Specific-activity buildup: A(t) = N sigma phi (1 - e^-lambda t) with N about 1.0e22 atoms per gram of natural cobalt, sigma
  about 37.2 b, and an illustrative moderated thermal flux of order 1e14 n per square centimetre per second gives a
  saturation activity of order 1e3 Ci/g, of which a two-year irradiation reaches about 0.23, of order 200 Ci/g; at a flux of
  order 1e13 the same two years give of order 20 Ci/g. The approach to saturation is slow because the 5.27-year half-life
  makes the decay constant small.

Neither estimate is a measured Kronos yield, and neither is a statement of plant production capacity, which depends on the
moderated-target design, the duty cycle and the handling, all of which are programme-level quantities outside this
public-baseline record.

## How the evidence was produced
This record stands on the public nuclear-data and transport stack, married to the Kronos code family (KODEX).

| Domain | Code / library | Role |
|--------|----------------|------|
| Reaction cross sections | ENDF/B-VIII.0, IRDFF-II, Atlas of Neutron Resonances | the 59Co(n,gamma), 59Co(n,2n) and industrial capture data |
| Decay data | NNDC, DDEP (BIPM-5) | half-lives, branching, the 1.173 and 1.332 MeV cascade |
| Neutron transport / moderation | OpenMC with DAGMC | moderating a fast field to a thermal one at a conceptual target station |
| Activation / build-up | FISPACT-II | the cobalt-60 build-up and decay, with 60Co burnup |
| Kronos families | KISO (isotope), KBREED (breeding) | drive the public engines; published at github.com/KronosFE/kronos-ml |

The figures in this package are regenerated analytically from the public data by `scripts/KFE-122_make_figures.py`; the
excitation function, the industrial capture comparison and the conceptual buildup line read directly from the CSVs in `data/`.

## Validation standard
Two explicit tiers, never conflated:
- **Established**: textbook public nuclear data, cited to its library, or a figure that follows directly from public canon
  (the 14.1 MeV source strength from 85.04 MW; the capture cross section and its spectrum dependence; the decay cascade; the
  industrial capture comparison).
- **Honest finding**: a clearly-labelled conceptual estimate (the specific-activity buildup), or a real limitation carried
  openly (the moderation requirement; the fluence-limited, carrier-added specific activity; the conceptual target
  engineering). None of these is a measured Kronos result.

## The honest gate
1. **No measured Kronos yield.** Every production-relevant number is public physics or an analytic order-of-magnitude estimate
   from public physics. No cobalt-60 production rate for any Kronos machine is measured or claimed.
2. **Spectrum mismatch, resolved by moderation.** 59Co(n,gamma)60Co is a thermal-capture reaction; the bare 14.1 MeV field is
   the wrong spectrum, and the route works only in a moderated, thermalized region, where the achievable thermal flux is more
   modest than in a dedicated high-flux reactor.
3. **Fluence-limited, carrier-added product.** On monoisotopic cobalt the product is always carrier-added, its specific
   activity is set by fluence and the 5.27-year half-life makes buildup slow, and at high flux the product is itself consumed
   by 60Co(n,gamma) and 60Co(n,2n).
4. **Conceptual target engineering.** A moderated target station that suppresses the 59Co(n,2n)58Co contaminant and removes
   the deposited heat is a real engineering task addressed here only at a conceptual level.

## Firewall (public-safe by construction)
This package is a public, public-baseline record. It contains no financials, no supply-chain or procurement specifics, no
intellectual-property framing, and no legal or review meta. Compute and facility descriptions are kept qualitative. The
breeder (Hyperion) is named by function as a 14.1 MeV neutron source with a fuel mission and no net-electricity claim;
industrial-isotope production is a co-product of its neutron economy, never a power or revenue claim. Absolute production
capacity, economics and siting are programme-level matters outside this deposit.

`scripts/KFE-122_verify_canon.py` asserts the public canon and nuclear-data anchors are present in the paper and that the
competing-interests line is exact.

## Record history
Original record, first published in the December 2026 Edition. It has no prior version and supersedes nothing. Built to the
Dec 2026 Edition template: branded hero, visual abstract, banded-pill results scorecard, dark/light, print-clean, table of
contents, page-per-section PDF, DataCite interlinks, KODEX married in, and this reproducibility package.

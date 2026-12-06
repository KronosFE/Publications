# Provenance & validation, KFE-125

## Source of the numbers
This is an **original** record, not a re-run of a frozen simulation, so its numbers come from three clearly separated
places, and the record keeps them separate throughout.

**Public canon (Kronos performance).** The breeder performance values are frozen public-canon anchors, carried verbatim from
the Kronos public freeze with their serials attached: fusion power 85.04 MW and gain Q 3.076 and plasma current 9.66 MA
(BR-L1-A1); neutron power 67.79 MW, about 0.800 of the fusion power, carried by 14.1 MeV DT neutrons (BR-OUT-3). The serials
resolve in the Physics De-Risking Register (KFE-001).

**Public nuclear data.** The physics that sets the spectrum fit is established public data, cited to its library:
- 100Mo(n,2n)99Mo excitation function: threshold near 9 MeV, broad peak about 1.5 b at 14 to 15 MeV (ENDF/B-VIII.0, and the
  IRDFF-II dosimetry library).
- 98Mo(n,gamma)99Mo thermal capture: about 0.13 b, the low-specific-activity reactor route (ENDF/B-VIII.0).
- 235U(n,f) cumulative mass-99 chain yield: about 6.1%, the incumbent no-carrier-added fission route (ENDF/B-VIII.0).
- 100Mo(gamma,n)99Mo giant-dipole-resonance peak about 150 mb and 100Mo(p,2n)99mTc peak about 280 mb (IAEA photonuclear and
  charged-particle evaluations), for the accelerator-modality comparison.
- Decay data: Mo-99 half-life 65.94 h; Tc-99m half-life 6.01 h, 140.5 keV gamma (NNDC, DDEP / BIPM-5).

**Public supply context.** The supply picture is drawn from the open public reviews, not from any internal source:
- The concentration of molybdenum-99 production in a small number of research reactors, several commissioned in the 1960s;
  the just-in-time decay chain that cannot be held in stock; the highly-enriched-uranium legacy and the push to non-HEU and
  fission-free routes; and the worldwide shortages of 2009 and 2010 (OECD/NEA 2010 and 2019; NAS 2016).
- The resilience argument for a mixed production base, of diverse modality and geography, which the open reviews make
  repeatedly.

**Derived figure (clearly labelled, from public canon).** One figure is an order-of-magnitude estimate and is labelled as
such wherever it appears: dividing the public fusion power 85.04 MW by the 17.59 MeV released per DT reaction gives of order
3e19 neutrons per second at 14.1 MeV. It is used only to establish the physical setting. It is not a measured Kronos yield,
and it is not converted to a production capacity.

This record states **no production capacity, no cost, no price, no market size, and no supplier or procurement detail**,
because those are not public, are not derivable from public canon, and are not the subject of a public-baseline physics-and-
supply assessment.

## How the evidence was produced
This record stands on the public nuclear-data and transport stack, married to the Kronos code family (KODEX).

| Domain | Code / library | Role |
|--------|----------------|------|
| Reaction cross sections | ENDF/B-VIII.0, IRDFF-II | the 100Mo(n,2n), 98Mo(n,gamma) and 235U data that set the spectrum fit |
| Decay data | NNDC, DDEP (BIPM-5) | half-lives and the 140.5 keV line |
| Neutron transport | OpenMC with DAGMC | the fast-neutron field at a conceptual target station |
| Activation | FISPACT-II | the activation behind the qualitative suitability reading |
| Supply context | OECD/NEA, NAS 2016 | the open public supply reviews |
| Kronos families | KISO (isotope), KFORGE (forge) | drive the public engines; published at github.com/KronosFE/kronos-ml |

The figures in this package are regenerated analytically from the public data by `scripts/KFE-125_make_figures.py`; the
neutron-energy map, the modality comparison and the reaction-class suitability read directly from the CSVs in `data/`.

## Validation standard
Two explicit tiers, never conflated:
- **Established**: public supply context from the open reviews, textbook public nuclear data cited to its library, or a
  figure that follows directly from public canon (the energy-axis placement; the cross-section peak on the DT line; the
  modality comparison; the fission-free character).
- **Honest finding**: a deliberately qualitative judgement carried openly (the resilience argument; the complement, not
  replacement, placement), the scope restriction that keeps capacity, economics and siting out, or a real limitation (the
  carrier-added specific activity). None of these is an internal Kronos capacity, cost, or supply figure.

## The honest gate
1. **No internal supply or capacity figure.** Every quantitative statement is public canon, public nuclear data, or public
   supply context. The one derived figure is a clearly-labelled order-of-magnitude source strength, used only for setting.
   No production capacity, cost, price, market size, or supplier is stated.
2. **Carrier-added product.** Many fast-neutron products, the (n,2n) included, give low-specific-activity material that needs
   a different generator chemistry rather than the classic alumina column; a fusion source is a complement to, not a
   replacement for, no-carrier-added fission supply (NAS 2016; IAEA NF-T-5.4).
3. **Qualitative by scope.** Absolute production capacity, economics and siting are programme-level matters addressed here
   only qualitatively, reported separately and not part of this public-baseline deposit.

## Firewall (public-safe by construction)
This package is a public, public-baseline record. It contains no financials, no supply-chain or procurement specifics, no
production-capacity figure, no intellectual-property framing, and no legal or review meta. Compute and facility descriptions
are kept qualitative. The breeder (Hyperion) is named by function as a 14.1 MeV neutron source with a fuel mission and no
net-electricity claim; radioisotope production is a co-product of its neutron economy, never a power or revenue claim.

`scripts/KFE-125_verify_canon.py` asserts the public canon and nuclear-data anchors are present in the paper and that the
competing-interests line is exact.

## Record history
Original record, first published in the December 2026 Edition. It has no prior version and supersedes nothing. Built to the
Dec 2026 Edition template: branded hero, visual abstract, banded-pill results scorecard, dark/light, print-clean, table of
contents, page-per-section PDF, DataCite interlinks, KODEX married in, and this reproducibility package.

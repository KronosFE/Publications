# Provenance & validation, KFE-116

## Source of the numbers
This is an **original** record, not a re-run of a frozen simulation, so its numbers come from two clearly separated places,
and the record keeps them separate throughout.

**Public canon (Kronos performance).** The breeder performance values are frozen public-canon anchors, carried verbatim from
the Kronos public freeze with their serials attached: fusion power 85.04 MW and gain Q 3.076 and plasma current 9.66 MA
(BR-L1-A1); neutron power 67.79 MW, about 0.800 of the fusion power, carried by 14.1 MeV DT neutrons (BR-OUT-3); and the
negative triangularity -0.30 (BR-L1-A7). The serials resolve in the Physics De-Risking Register (KFE-001).

**Public nuclear data.** All of the nuclear physics is established public data, cited to its library:
- 100Mo(n,2n)99Mo excitation function: threshold near 8.4 MeV, broad peak about 1.5 b at 14 to 15 MeV (ENDF/B-VIII.0, and the
  IRDFF-II dosimetry library).
- 98Mo(n,gamma)99Mo thermal capture: about 0.13 b, low specific activity (ENDF/B-VIII.0).
- 235U(n,f) cumulative mass-99 chain yield: about 6.1% (ENDF/B-VIII.0).
- 100Mo(gamma,n)99Mo giant-dipole-resonance peak about 150 mb, and 100Mo(p,2n)99mTc peak about 280 mb (IAEA photonuclear and
  charged-particle evaluations).
- Decay data: Mo-99 half-life 65.94 h, about 87.5% branching to Tc-99m; Tc-99m half-life 6.01 h, 140.5 keV gamma at about 89%;
  Tc-99 ground-state half-life 2.11e5 yr to stable Ru-99 (NNDC, DDEP / BIPM-5).
- Molybdenum isotopic abundances: 100Mo 9.74%, 98Mo 24.39% (IUPAC).

**Conceptual estimates (clearly labelled, derived from public data).** Two figures are order-of-magnitude estimates and are
labelled as such wherever they appear:
- Source strength: dividing the public fusion power 85.04 MW by the 17.59 MeV released per DT reaction gives of order 3e19
  neutrons per second at 14.1 MeV.
- Saturation activity: A_sat = N sigma phi with N about 6e23 atoms per 100 g of 100Mo, sigma about 1.5 b, and an illustrative
  fast flux of order 1e14 n per square centimetre per second gives a saturation activity of order 1e3 Ci per 100 g (about
  2400 Ci), scaling linearly with flux and enrichment; a one-week irradiation reaches about 0.83 of saturation.

Neither estimate is a measured Kronos yield, and neither is a statement of plant production capacity, which depends on the
target-station design, the duty cycle and the processing throughput, all of which are programme-level quantities outside this
public-baseline record.

## How the evidence was produced
This record stands on the public nuclear-data and transport stack, married to the Kronos code family (KODEX).

| Domain | Code / library | Role |
|--------|----------------|------|
| Reaction cross sections | ENDF/B-VIII.0, IRDFF-II | the 100Mo(n,2n), 98Mo(n,gamma) and 235U fission data |
| Decay data | NNDC, DDEP (BIPM-5) | half-lives, branching, the 140.5 keV line |
| Neutron transport | OpenMC with DAGMC | the fast-neutron field at a conceptual target station |
| Activation / build-up | FISPACT-II | the molybdenum-99 build-up and decay |
| Kronos families | KISO (isotope), KBREED (breeding) | drive the public engines; published at github.com/KronosFE/kronos-ml |

The figures in this package are regenerated analytically from the public data by `scripts/KFE-116_make_figures.py`; the
excitation function, the route comparison and the conceptual saturation-yield line read directly from the CSVs in `data/`.

## Validation standard
Two explicit tiers, never conflated:
- **Established**: textbook public nuclear data, cited to its library, or a figure that follows directly from public canon
  (the 14.1 MeV source strength from 85.04 MW; the cross-section peak on the DT line; the decay chain; the route comparison).
- **Honest finding**: a clearly-labelled conceptual estimate (the saturation activity), or a real limitation carried openly
  (the carrier-added specific activity; the conceptual target engineering). None of these is a measured Kronos result.

## The honest gate
1. **No measured Kronos yield.** Every production-relevant number is public physics or an analytic order-of-magnitude estimate
   from public physics. No molybdenum-99 production rate for any Kronos machine is measured or claimed.
2. **Carrier-added product.** The (n,2n) route gives low-specific-activity molybdenum-99 that needs a different generator
   chemistry (gel-type, high-capacity sorbent, or a concentration step) rather than the classic alumina column; the route is a
   complement to, not a replacement for, no-carrier-added fission supply (NAS 2016; IAEA NF-T-5.4).
3. **Conceptual target engineering.** Target heat removal under a high fast flux and recovery of the enriched 100Mo are real
   engineering tasks addressed here only at a conceptual level.

## Firewall (public-safe by construction)
This package is a public, public-baseline record. It contains no financials, no supply-chain or procurement specifics, no
intellectual-property framing, and no legal or review meta. Compute and facility descriptions are kept qualitative. The
breeder (Hyperion) is named by function as a 14.1 MeV neutron source with a fuel mission and no net-electricity claim;
medical-isotope production is a co-product of its neutron economy, never a power or revenue claim. Absolute production
capacity, economics and siting are programme-level matters outside this deposit.

`scripts/KFE-116_verify_canon.py` asserts the public canon and nuclear-data anchors are present in the paper and that the
competing-interests line is exact.

## Record history
Original record, first published in the December 2026 Edition. It has no prior version and supersedes nothing. Built to the
Dec 2026 Edition template: branded hero, visual abstract, banded-pill results scorecard, dark/light, print-clean, table of
contents, page-per-section PDF, DataCite interlinks, KODEX married in, and this reproducibility package.

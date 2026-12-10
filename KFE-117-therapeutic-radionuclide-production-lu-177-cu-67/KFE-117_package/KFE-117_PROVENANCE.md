# Provenance & validation, KFE-117

## Source of the numbers
This is an **original** record, not a re-run of a frozen simulation, so its numbers come from two clearly separated places,
and the record keeps them separate throughout.

**Public canon (Kronos performance).** The breeder performance values are frozen public-canon anchors, carried verbatim from
the Kronos public freeze with their serials attached: fusion power 85.04 MW and gain Q 3.076 and plasma current 9.66 MA
(BR-L1-A1); neutron power 67.79 MW, about 0.800 of the fusion power, carried by 14.1 MeV DT neutrons (BR-OUT-3); and the
negative triangularity -0.30 (BR-L1-A7). The serials resolve in the Physics De-Risking Register (KFE-001).

**Public nuclear data.** All of the nuclear physics is established public data, cited to its library:
- 67Zn(n,p)67Cu excitation function: a fast threshold reaction with about 44 mb at 14.1 MeV and about 48 mb near 16 to 18 MeV, and an
  effective cross section of about 0.9 mb averaged over a fission-neutron spectrum (ENDF/B-VIII.0, and the IRDFF-II dosimetry
  library; the 14 MeV value is consistent with measured activation data near 14.5 MeV).
- 176Lu(n,gamma)177Lu thermal capture: about 2090 b, set by a strong low-energy resonance; the carrier-added direct route
  (ENDF/B-VIII.0).
- 176Yb(n,gamma)177Yb thermal capture: about 2.4 b; the no-carrier-added indirect route, whose 177Yb product beta-decays to
  177Lu (ENDF/B-VIII.0, NNDC).
- Decay data: lutetium-177 half-life 6.647 d (to stable Hf-177), principal beta endpoint about 497 keV, imaging gammas at
  208.4 keV and 112.9 keV; the long-lived isomer 177mLu half-life 160.4 d; ytterbium-177 half-life 1.9 h; copper-67 half-life
  61.83 h (to stable Zn-67), beta endpoint about 562 keV, imaging gamma 184.6 keV at about 48.7 percent (NNDC, DDEP / BIPM-5).
- Isotopic abundances: 67Zn 4.04 percent, 176Lu 2.59 percent, 176Yb 12.76 percent (IUPAC).

**Conceptual estimates (clearly labelled, derived from public data).** Two figures are order-of-magnitude estimates and are
labelled as such wherever they appear:
- Source strength: dividing the public fusion power 85.04 MW by the 17.59 MeV released per DT reaction gives of order 3e19
  neutrons per second at 14.1 MeV.
- Copper-67 saturation activity: A_sat = N sigma phi with N about 9e23 atoms per 100 g of enriched 67Zn, sigma about 44 mb, and
  an illustrative fast flux of order 1e13 to 1e14 n per square centimetre per second gives a saturation activity of order 10 to
  100 Ci per 100 g, scaling linearly with flux and enrichment; a one-week irradiation reaches about 0.85 of saturation. The
  simple saturation formula is deliberately not applied to the direct 176Lu route, whose very large 2090 b cross section means
  target burnup and self-shielding, rather than a naive sigma-times-flux product, set the real yield.

Neither estimate is a measured Kronos yield, and neither is a statement of plant production capacity, which depends on the
target-station design, the duty cycle and the processing throughput, all of which are programme-level quantities outside this
public-baseline record.

## How the evidence was produced
This record stands on the public nuclear-data and transport stack, married to the Kronos code family (KODEX).

| Domain | Code / library | Role |
|--------|----------------|------|
| Reaction cross sections | ENDF/B-VIII.0, IRDFF-II | the 67Zn(n,p), 176Lu(n,gamma) and 176Yb(n,gamma) data |
| Decay data | NNDC, DDEP (BIPM-5) | half-lives, branching, the imaging gamma lines |
| Neutron transport | OpenMC with DAGMC | the fast and moderated field at a conceptual target station |
| Activation / build-up | FISPACT-II | the copper-67 and lutetium-177 build-up and decay |
| Kronos families | KISO (isotope), KBREED (breeding) | drive the public engines; published at github.com/KronosFE/kronos-ml |

The figures in this package are regenerated analytically from the public data by `scripts/KFE-117_make_figures.py`; the
excitation function, the two-route comparison and the conceptual saturation-yield line read directly from the CSVs in `data/`.

## Validation standard
Two explicit tiers, never conflated:
- **Established**: textbook public nuclear data, cited to its library, or a figure that follows directly from public canon
  (the 14.1 MeV source strength from 85.04 MW; the 67Zn(n,p) cross section on the DT line; the two Lu-177 thermal cross sections; the
  theranostic decay schemes).
- **Honest finding**: a clearly-labelled conceptual estimate (the copper-67 saturation activity), or a real limitation carried
  openly (the carrier-added specific activity and 177mLu impurity of the direct Lu-177 route; the thermal-flux and separation
  demands of the indirect route; the conceptual target engineering). None of these is a measured Kronos result.

## The honest gate
1. **No measured Kronos yield.** Every production-relevant number is public physics or an analytic order-of-magnitude estimate
   from public physics. No production rate for lutetium-177 or copper-67 at any Kronos machine is measured or claimed.
2. **Specific activity and purity.** The direct 176Lu route is carrier-added with a long-lived 177mLu impurity (160.4 d); the
   no-carrier-added 176Yb route needs very high thermal flux and a difficult Lu/Yb separation; the thermal routes are
   complements to, not replacements for, reactor supply (NNDC, IAEA).
3. **Conceptual target engineering.** Target heat removal, a moderated blanket position for the thermal routes, and recovery of
   the enriched 67Zn, 176Yb and 176Lu are real engineering tasks addressed here only at a conceptual level.

## Firewall (public-safe by construction)
This package is a public, public-baseline record. It contains no financials, no supply-chain or procurement specifics, no
intellectual-property framing, and no legal or review meta. Compute and facility descriptions are kept qualitative. The breeder
(Hyperion) is named by function as a 14.1 MeV neutron source with a fuel mission and no net-electricity claim; therapeutic-isotope
production is a co-product of its neutron economy, never a power or revenue claim. Absolute production capacity, economics and
siting are programme-level matters outside this deposit.

`scripts/KFE-117_verify_canon.py` asserts the public canon and nuclear-data anchors are present in the paper and that the
competing-interests line is exact.

## Record history
Original record, first published in the December 2026 Edition. It has no prior version and supersedes nothing. Built to the
Dec 2026 Edition template: branded hero, visual abstract, banded-pill results scorecard, dark/light, print-clean, table of
contents, page-per-section PDF, DataCite interlinks, KODEX married in, and this reproducibility package.

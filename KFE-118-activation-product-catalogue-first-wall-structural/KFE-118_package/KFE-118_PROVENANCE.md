# Provenance & validation, KFE-118

## Source of the numbers
This is an **original** record, not a re-run of a frozen simulation, so its numbers come from two clearly separated places,
and the record keeps them separate throughout.

**Public canon (Kronos performance).** The breeder performance values are frozen public-canon anchors, carried verbatim from
the Kronos public freeze with their serials attached: fusion power 85.04 MW and gain Q 3.076 and plasma current 9.66 MA
(BR-L1-A1); neutron power 67.79 MW, about 0.800 of the fusion power, carried by 14.1 MeV DT neutrons (BR-OUT-3); and the
negative triangularity -0.30 (BR-L1-A7). The serials resolve in the Physics De-Risking Register (KFE-001).

**Public nuclear data.** All of the activation and decay physics is established public data, cited to its library:
- Fast threshold cross sections at 14.1 MeV: 54Fe(n,p)54Mn about 0.30 b, 56Fe(n,p)56Mn 0.112 b, 58Ni(n,p)58Co about 0.30 b,
  27Al(n,alpha)24Na about 0.12 b, and 93Nb(n,2n)92mNb about 0.46 b (IRDFF-II, ENDF/B-VIII.0).
- Thermal (moderated-field) capture cross sections: 59Co(n,gamma)60Co 37.2 b, 186W(n,gamma)187W 38.0 b,
  181Ta(n,gamma)182Ta 20.5 b, 62Ni(n,gamma)63Ni 14.5 b, 50Cr(n,gamma)51Cr 15.4 b and 93Nb(n,gamma)94Nb 1.15 b
  (ENDF/B-VIII.0).
- Decay data: Mn-56 2.58 h, W-187 23.7 h and 686 keV, Cr-51 27.7 d and 320 keV, Co-58 70.9 d, Ta-182 114.4 d, Mn-54 312 d and
  834.8 keV, Fe-55 2.74 yr, Co-60 5.27 yr and 1173 and 1332 keV, Ni-63 100 yr, C-14 5700 yr, Nb-94 2.0e4 yr and 703 and
  871 keV, Ni-59 7.6e4 yr, and Al-26 7.17e5 yr (NNDC, DDEP / BIPM-5).

**Illustrative figures (clearly labelled, from the public literature).** The ranking of the material classes by activation
burden and the order-of-magnitude times to a hands-on recycling or clearance level, silicon carbide and vanadium alloys lowest,
reduced-activation steel at about a century, tungsten higher, copper alloys higher still, and conventional austenitic steel
above the threshold for millennia, are drawn from the public fusion-materials activation studies and are labelled as
illustrative wherever they appear. They are not Kronos results, and they depend on the spectrum, the fluence, the irradiation
history and the trace-impurity levels of the particular component.

No absolute activation inventory for any Kronos component, no component decay heat and no waste mass is computed or claimed,
because those depend on the exact spectrum, fluence, history and trace-element composition at the component, all of which are
component-level and procurement-level quantities outside this public-baseline record.

## How the evidence was produced
This record stands on the public activation and transport stack, married to the Kronos code family (KODEX).

| Domain | Code / library | Role |
|--------|----------------|------|
| Activation cross sections | ENDF/B-VIII.0, FENDL, IRDFF-II | the fast (n,p), (n,alpha), (n,2n) and moderated (n,gamma) channels |
| Decay data | NNDC, DDEP (BIPM-5) | half-lives, branching, the gamma lines |
| Neutron transport | OpenMC with DAGMC | the fast-neutron field and moderated spectrum at a component |
| Activation / inventory | FISPACT-II | the component activation, decay-heat and waste-class inventories |
| Kronos families | KMAT (materials), KBREED (breeding) | drive the public engines; published at github.com/KronosFE/kronos-ml |

The figures in this package are regenerated analytically from the public data by `scripts/KFE-118_make_figures.py`: the
shutdown-dose relay reads the catalogued half-lives, the material ranking reads the illustrative clearance timescales, and the
channel figure reads the fast dosimetry cross sections, all from the CSVs in `data/`.

## Validation standard
Two explicit tiers, never conflated:
- **Established**: textbook public nuclear data, cited to its library, or a conclusion that follows directly from public data and
  public canon (the channel set and cross sections; the half-lives and gamma lines; the shutdown-dose relay; the tramp-element
  origin of the long-lived tail).
- **Honest finding**: a clearly-labelled illustrative estimate from the public literature (the material-class ranking and the
  times to clearance), or a named open item (absolute component inventories are out of scope). None of these is a measured
  Kronos result.

## The honest gate
1. **No measured Kronos inventory.** Every quantity is public nuclear data or a clearly-labelled illustrative figure from the
   open literature. No component activation inventory for any Kronos machine is computed or claimed.
2. **Illustrative material ranking.** The ordering of the material classes and the times to clearance are order-of-magnitude
   figures from the public fusion-materials literature; the absolute values depend on component-level spectrum, fluence and
   trace-impurity levels.
3. **Generic material classes only.** The record discusses public material classes, reduced-activation steel, tungsten, silicon
   carbide, copper alloys and vanadium alloys, and public impurity chemistry (cobalt, niobium, nickel, molybdenum); it discloses
   no internal Kronos material composition or bill-of-materials.

## Firewall (public-safe by construction)
This package is a public, public-baseline record. It contains no financials, no supply-chain or procurement specifics, no
internal material compositions or impurity levels, no intellectual-property framing, and no legal or review meta. The breeder
(Hyperion) is named by function as a 14.1 MeV neutron source with a fuel mission and no net-electricity claim; the activation
discussed is a property of its neutron economy, never a power or revenue claim. Absolute activation inventories, decay heat,
waste mass, economics and siting are programme-level matters outside this deposit.

`scripts/KFE-118_verify_canon.py` asserts the public canon and nuclear-data anchors are present in the paper and that the
competing-interests line is exact.

## Record history
Original record, first published in the December 2026 Edition. It has no prior version and supersedes nothing. Built to the
Dec 2026 Edition template: branded hero, visual abstract, banded-pill results scorecard, dark/light, print-clean, table of
contents, page-per-section PDF, DataCite interlinks, KODEX married in, and this reproducibility package.

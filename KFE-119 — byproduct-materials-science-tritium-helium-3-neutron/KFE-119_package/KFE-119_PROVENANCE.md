# Provenance & validation, KFE-119

## Source of the numbers
This is an **original** record, not a re-run of a frozen simulation, so its numbers come from two clearly separated places,
and the record keeps them separate throughout.

**Public canon (Kronos performance).** The breeder performance values are frozen public-canon anchors, carried verbatim from
the Kronos public freeze with their serials attached: fusion power 85.04 MW and gain Q 3.076 and plasma current 9.66 MA
(BR-L1-A1); neutron power 67.79 MW, about 0.800 of the fusion power, carried by 14.1 MeV DT neutrons (BR-OUT-3); and the
negative triangularity -0.30 (BR-L1-A7). The serials resolve in the Physics De-Risking Register (KFE-001).

**Public nuclear data.** All of the nuclear physics is established public data, cited to its library:
- 6Li(n,alpha)T: thermal cross section about 940 b (1/v), reaction Q +4.78 MeV; the dominant low-energy breeding reaction
  (ENDF/B-VIII.0; IAEA neutron cross-section standards).
- 7Li(n,n'alpha)T: endothermic, reaction threshold about 2.47 MeV, cross section about 0.3 b near 14 MeV; breeds and returns
  a neutron (ENDF/B-VIII.0).
- 3He(n,p)T: thermal cross section about 5330 b, reaction Q +0.764 MeV; the large cross section that makes helium-3 a
  neutron-economy actor that reverts to tritium under a flux (ENDF/B-VIII.0; IAEA neutron cross-section standards).
- Tritium decay: half-life 12.32 yr, beta endpoint 18.6 keV, mean beta energy about 5.7 keV, to stable helium-3; decay
  constant lambda = ln2 / 12.32 yr, so about 5.5 percent of a held inventory per year (NNDC, DDEP / BIPM-5, NIST half-life).
- Lithium isotopic abundances: 6Li 7.59 percent, 7Li 92.41 percent (IUPAC).
- Neutron multipliers: (n,2n) thresholds about 1.85 MeV (beryllium) and about 7 MeV (lead), both populated by the 14.1 MeV
  source neutron (public evaluated libraries).

**Conceptual / illustrative (clearly labelled, derived from public data).** Two items are estimates and are labelled as such
wherever they appear:
- Source strength: dividing the public fusion power 85.04 MW by the 17.59 MeV released per DT reaction gives of order 3e19
  neutrons per second at 14.1 MeV.
- Neutron-economy budget (Figure 2): a schematic waterfall per source neutron using illustrative open-literature shares for
  multiplication, parasitic absorption and leakage, and the required breeding-ratio margin of about 1.05 to 1.15 from the open
  literature (Abdou, Sawan-Abdou). These shares are not a Kronos-specific breeding ratio.

Neither item is a measured Kronos inventory or breeding ratio, and neither is a statement of fuel-cycle capacity, doubling
time or reserve, which depend on the blanket design and the plant and are programme-level quantities outside this
public-baseline record.

## How the evidence was produced
This record stands on the public nuclear-data and fuel-cycle stack, married to the Kronos code family (KODEX).

| Domain | Code / library | Role |
|--------|----------------|------|
| Breeding / helium-3 cross sections | ENDF/B-VIII.0, IAEA neutron cross-section standards | 6Li(n,alpha), 7Li(n,n'alpha), 3He(n,p) data |
| Decay data | NNDC, DDEP (BIPM-5), NIST | tritium half-life, endpoint, mean beta energy |
| Neutron transport / breeding ratio | OpenMC with DAGMC | the breeding ratio of a blanket (method, not a Kronos result) |
| Fuel-cycle inventory dynamics | open-literature fuel-cycle balance model | the bred minus burned minus decayed ledger |
| Kronos families | KFUEL (fuel cycle), KBREED (breeding) | drive the public engines; published at github.com/KronosFE/kronos-ml |

The figures in this package are regenerated analytically from the public data by `scripts/KFE-119_make_figures.py`; the
cross-section curves, the tritium-to-helium-3 ingrowth and the conceptual neutron-economy budget read directly from the CSVs
in `data/`.

## Validation standard
Two explicit tiers, never conflated:
- **Established**: textbook public nuclear data, cited to its library, or a figure that follows directly from public canon
  (the 14.1 MeV source strength from 85.04 MW; the breeding and helium-3 cross sections; the tritium decay to helium-3; the
  breeding-ratio requirement).
- **Honest finding**: a clearly-labelled conceptual estimate (the neutron-economy budget), or a real limitation carried
  openly (the narrow window between achievable and required breeding ratio; the absence of any measured Kronos inventory).

## The honest gate
1. **No measured Kronos inventory or breeding ratio.** Every production-relevant number is public physics or a
   clearly-labelled estimate from public physics. No tritium inventory, breeding ratio, doubling time or helium-3 quantity for
   any Kronos machine is measured or claimed.
2. **Self-sufficiency is engineered, not given.** The achievable and required breeding ratios sit close together in the open
   literature, so tritium self-sufficiency is a matter of blanket, multiplier and inventory design and is not guaranteed by
   physics alone (Abdou 2021; Sawan-Abdou 2006).
3. **Helium-3 is not a product.** Helium-3 is the stable terminus of a decay the cycle works to minimise and a neutron-economy
   actor through its 5330 b (n,p) cross section; it is an accounting quantity, never a commodity or revenue stream.

## Firewall (public-safe by construction)
This package is a public, public-baseline record. It contains no financials, no supply-chain or procurement specifics, no
intellectual-property framing, and no legal or review meta. Compute and facility descriptions are kept qualitative. The
breeder (Hyperion) is named by function as a 14.1 MeV neutron source with a fuel mission and no net-electricity claim; the
tritium and helium-3 inventory is treated as neutron-economy science, never a power or revenue claim. Absolute inventories,
economics and siting are programme-level matters outside this deposit.

`scripts/KFE-119_verify_canon.py` asserts the public canon and nuclear-data anchors are present in the paper and that the
competing-interests line is exact.

## Record history
Original record, first published in the December 2026 Edition. It has no prior version and supersedes nothing. Built to the
Dec 2026 Edition template: branded hero, visual abstract, banded-pill results scorecard, dark/light, print-clean, table of
contents, page-per-section PDF, DataCite interlinks, KODEX married in, and this reproducibility package.

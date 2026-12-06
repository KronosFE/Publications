# Provenance & validation, KFE-124

## Source of the numbers
This is an **original** methods record, not a re-run of a frozen simulation, so its numbers come from two clearly separated
places, and the record keeps them separate throughout.

**Public canon (Kronos performance).** The breeder performance values are frozen public-canon anchors, carried verbatim from
the Kronos public freeze with their serials attached: fusion power 85.04 MW and gain Q 3.076 and plasma current 9.66 MA
(BR-L1-A1); neutron power 67.79 MW, about 0.800 of the fusion power, carried by 14.1 MeV DT neutrons (BR-OUT-3); and the
negative triangularity -0.30 (BR-L1-A7). The serials resolve in the Physics De-Risking Register (KFE-001). The breeder is
used here strictly as a 14.1 MeV neutron source.

**Public engineering and radiochemistry.** The target and separation content is established public practice, cited to its
source:
- Target forms and encapsulation: metal foils, discs and pins; pressed and sintered oxide pellets; encapsulated radium and
  thorium forms (IAEA target-technology and production manuals, IAEA-TECDOC-1340; IAEA TRS-465).
- Enrichment practice: isotopically enriched parent nuclides raise the production rate and suppress competing channels, as in
  the public reactor and cyclotron routes.
- Separation families: ion-exchange chromatography, solvent extraction, and resin-supported extraction chromatography (the
  diglycolamide DGA, TRU, UTEVA and LN resins; Horwitz et al.; Lieser, Nuclear and Radiochemistry).
- Decontamination factors: of order 10^2 to 10^4 for ion exchange and solvent extraction and 10^3 to 10^6 for extraction
  chromatography per process, raised by multistage and counter-current operation (established public radiochemistry).
- Product half-lives: Mo-99 65.94 h, Tc-99m 6.01 h, Lu-177 6.647 d, Cu-67 61.83 h, Ac-225 9.92 d, Ra-223 11.43 d, Co-60
  5.271 yr (NNDC, DDEP / BIPM-5).

**Closed-form estimates (clearly labelled, derived from public physics).** Two figures are analytic estimates and are
labelled as such wherever they appear:
- Conduction-limited target temperature: for a cooled slab of half-thickness L with uniform volumetric heating q''' and
  thermal conductivity k, the centre-line temperature rise is delta T = q''' L^2 / 2k; plotted for an illustrative q''' of
  order 10 W cm^-3 and conductivities of about 5, 40 and 140 W m^-1 K^-1. A generic one-dimensional estimate, not a measured
  Kronos target temperature.
- Processing-time fraction: the fraction of product activity surviving a separation of duration t is f = (1/2)^(t/T_half),
  set entirely by the product half-life.

Neither estimate is a measured Kronos target performance or separation yield, and neither is a statement of plant production
capacity, which depends on the target-station design, the duty cycle and the processing throughput, all of which are
programme-level quantities outside this public-baseline record.

## How the evidence was produced
This record stands on the public transport, activation and radiochemistry stack, married to the Kronos code family (KODEX).

| Domain | Code / library | Role |
|--------|----------------|------|
| Neutron transport | OpenMC with DAGMC | the fast-neutron field and heating at a conceptual target station |
| Activation / build-up | FISPACT-II | the product build-up and the activation inventory |
| Decay data | NNDC, DDEP (BIPM-5) | the product half-lives |
| Radiochemistry | IAEA; Horwitz; Lieser | the target forms, separation families and decontamination factors |
| Kronos families | KISO (isotope), KMAT (materials) | drive the public engines; published at github.com/KronosFE/kronos-ml |

The figures in this package are regenerated analytically from the public data by `scripts/KFE-124_make_figures.py`; the
conduction temperature, the decontamination-factor ranges and the processing-time fraction read directly from the CSVs in
`data/`.

## Validation standard
Two explicit tiers, never conflated:
- **Established**: established public engineering or radiochemistry practice, cited to its source, or a relation that follows
  directly from public nuclear data (the target forms; the enrichment practice; the separation families and decontamination
  factors; the element-pairing rule; the processing-time relation).
- **Honest finding**: a real engineering constraint or a clearly-labelled conceptual design item (the conduction-limited
  target heat removal; the recovery of the enriched feedstock and the remote hot-cell handling). None of these is a measured
  Kronos result.

## The honest gate
1. **No measured Kronos target performance.** Every target or separation number is established public engineering or
   radiochemistry, or an analytic estimate from public physics. No target performance or separation yield for any Kronos
   machine is measured or claimed.
2. **Conceptual target heat removal.** The conduction limit (delta T = q''' L^2 / 2k) sets the design direction, thin and
   conductive, firmly cooled, but the station-specific heating and the resulting target are programme-level, addressed here
   only conceptually.
3. **Conceptual back end.** Recovery and recycle of the enriched feedstock, and the remote, alpha-contained separations the
   actinide routes require, are established industry engineering but a Kronos-specific design task; absolute capacity,
   economics and siting are reported separately (KFE-125).

## Firewall (public-safe by construction)
This package is a public, public-baseline record. It contains no financials, no supply-chain or procurement specifics, no
intellectual-property framing, and no legal or review meta. Compute and facility descriptions are kept qualitative. The
breeder (Hyperion) is named by function as a 14.1 MeV neutron source with a fuel mission and no net-electricity claim;
isotope production is a co-product of its neutron economy, never a power or revenue claim. Absolute production capacity,
economics and siting are programme-level matters outside this deposit.

`scripts/KFE-124_verify_canon.py` asserts the public canon and product half-life anchors are present in the paper and that
the competing-interests line is exact.

## Record history
Original record, first published in the December 2026 Edition. It has no prior version and supersedes nothing. Built to the
Dec 2026 Edition template: branded hero, visual abstract, banded-pill results scorecard, dark/light, print-clean, table of
contents, page-per-section PDF, DataCite interlinks, KODEX married in, and this reproducibility package.

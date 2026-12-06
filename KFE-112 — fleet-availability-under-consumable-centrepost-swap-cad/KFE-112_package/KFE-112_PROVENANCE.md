# Provenance & validation, KFE-112

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its register
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the model that produced it and
the conditions under which it holds. Full precision is not claimed beyond the public canon rounding (for example the forced
availabilities 0.838 / 0.958 / 0.988, total availabilities 73.4% / 88.4% / 95.0%, the capacity-factor band 68-78 / 86-90 /
94-96%, the sized fleets 4 / 2 / 2 and 6 / 4 / 3, and the centrepost coil life 0.003 to 0.58 fpy).

## How the evidence was produced
The fleet model consumes a small set of physics anchors and then runs a reproducible reliability model:

| Domain | Code | Role |
|--------|------|------|
| Design point | KRONOS_TOOLKIT (KODEX) | reduced-order 0-D power and particle balance at the frozen operating point (P_fus 85.04 MW, Q 3.076, I_p 9.66 MA); the source strength and burn rate that fix the neutron loading of every subsystem (BR-L1-A1) |
| Centrepost life-limit | OpenMC + DAGMC | three-dimensional continuous-energy Monte-Carlo neutron transport on ENDF/B-VIII.0 with CAD tracking; the fast-fluence-versus-inboard-shield law that fixes the coil life (0.003 to 0.58 fpy) and so the planned-outage cadence (BR-L1-A13b) |
| Series-system availability | anchor-pinned scalar solve | a single scalar per regime solved by bisection so the eight-class series product reproduces the frozen forced-availability anchor exactly, preserving the physical ranking of the classes (AG-L1-A3) |
| Capacity-factor distribution | event-driven alternating-renewal Monte-Carlo | seeded simulation over the eight classes (exponential up-times, lognormal repair), 20,000 mission-years per scenario, returning the annual capacity-factor distribution and its percentile band (HX-01) |
| Fleet coverage | calendar-weighted k-of-N functional | exact binomial coverage with the staggered-maintenance calendar weight, evaluated for N = 1..8 and k in {1, 2}, read off at the 99% target (AG-L1-A3) |

The series-system and the event-driven Monte-Carlo are two independent computational paths to the same forced availability; they
agree to better than 0.5 percentage points in every regime, and the Monte-Carlo running mean converges onto the frozen anchor with
the standard M^-1/2 law. This reproduces the independent post-freeze hardening result HX-01, which re-ran the capacity-factor
Monte-Carlo on the in-house node and recovered forced availabilities of 0.833 / 0.957 / 0.988 and the same percentile band. The
physics anchors were produced on a GPU high-performance-computing campaign; the fleet model itself is lightweight and runs on an
in-house verification node so that it never contends with the training fleet. No hardware model or vendor is named, and no
compute-cost figure is reported.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Reproduced**: the quantity is re-run from frozen inputs on the seeded model and matched to all printed digits (the series
  product is pinned to the anchor by construction; the Monte-Carlo agrees to better than 0.5 percentage points).
- **Deferred**: a named strengthening item carried openly, not yet a completed production number.

Two open items are carried as honest, bounded statements. First: every per-class mean time between failures and mean time to
repair is a representative fusion-plant RAMI value drawn from the reactor-study and failure-rate-database literature, not yet a
Kronos-measured datum, because no Kronos hardware has yet accumulated operating hours; the envelope is therefore a scenario
bracket, and the load-bearing outputs are the reproducible sizing rule and the stable sensitivity ranking, both robust across that
bracket. Second: the coverage functional assumes statistically independent units; common-cause coupling across co-sited units is
unmodelled and would raise the sized fleet. Quantifying the common-cause factors from the first multi-unit operating data, and
replacing the literature priors with measured values, is the follow-on that turns the bracket into a specification. Neither item
changes the load-bearing conclusions: the sizing rule and the stable reliability-budget ranking survive the bracket.

## Firewall (public-safe by construction)
This package is the **public reliability-engineering evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped. Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"; an "in-house
   verification node"), with no hardware model or vendor named, and no compute-spend figure appears.
2. **Scope-level.** No net-electricity claim is made for the breeder; capacity factor is the fraction of calendar hours a unit
   operates and delivers its neutron-source and breeding mission. No supply-chain, blueprint, or roadmap content beyond the public
   canon timeline appears; economics is reported separately and is not part of this deposit. The breeder centrepost (16.84 T peak
   field) and the separate burner plug coil are kept as the two distinct magnet systems they are and are never conflated.

`scripts/KFE-112_verify_canon.py` asserts the public canon is present, the competing-interests line is exact, and no forbidden
internal-canon token appears in the paper.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results scorecard,
  dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the component-class basis, the availability envelope, the coverage curves and the centrepost
  cadence are shipped as CSV/JSON and rendered as inline figures regenerated from data by a seeded model.
- **Interlinking:** DataCite `relatedIdentifiers` to the swap-logistics companion, the centrepost life-limiter, the operating-window
  synthesis, the prognostics and remaining-useful-life study, the breeding-fleet study, and the register; a human-readable
  `KFE-112_RELATED.md`.
- **KODEX married in:** the reliability model is published with the paper and linked at github.com/KronosFE/kronos-ml with a
  reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon verifier.

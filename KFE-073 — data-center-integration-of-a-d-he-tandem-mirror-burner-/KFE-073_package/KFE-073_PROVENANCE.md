# Provenance & validation, KFE-073

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive the engineering; it holds each anchor exactly and records the model that
produced it and the conditions that make it hold. The facility anchors are the Tier-IV availability result (a baseline
N+1 fleet of 2000-hour-MTBF modules clears 99.995 percent only 13 percent of the time, while an N+2 fleet reaches 0.77
and an 8000-hour-MTBF module reaches 0.85, MV-CX-22); the behind-the-meter placement advantage (delivered availability
98.5 against 92.2 percent, time-to-power 30 against 78 months, MV-CX-18); the PUE lever stack (1.35 to 1.17, energy-reuse
effectiveness 0.92 at a reuse factor 0.25, MV-CX-14); the absorption-cooling balance (COP 1.35, electric cooling 16.7 to
1.5 MWe, a 91 percent reduction, MV-CX-12); the heat-reuse balance (capture fraction 0.90 at 55 C, heat-pump COP 8.7,
reuse factor near 1.0, MV-CX-13); the capacity-factor firming relation (baseload about 1.2x nameplate, renewables 3.3 to
4.8x, MV-CX-23); the combined-heat-and-power utilisation (about 42 to 64 percent, MV-CX-15); and the maintenance-exposure
model (N+1 about 10,190 against N+2 about 856 minutes a year, MV-CX-24). The inherited burner operating point the study
sits on is Q_E 1.318, recirculating fraction 0.76, about 850 MW net electric, plug field 26.49 T, direct-converter
efficiency 0.70 (design basis; 0.49 floor) (BU-L1-A1).

## How the evidence was produced
Each anchor names the model that produced it. The public code stack for the facility integration:

| Domain | Code | Role |
|--------|------|------|
| Fleet availability | Monte-Carlo availability simulator | discrete-event, alternating-renewal modules (exponential times-to-failure and times-to-repair), finite repair crew, staggered maintenance, over a one-year horizon; 2500 independent realisations; Tier-IV attainment is the fraction clearing 99.995 percent |
| Reliability closed form | k-out-of-M evaluator | A_sys = sum of C(M,k) a^k (1-a)^(M-k) for k >= N; leading unavailability C(M, r+1) q^(r+1); evaluated in parallel as an independent cross-check |
| Burner operating point | KRONOS Research Toolkit solve_mirror | 0-D tandem-mirror power balance fixing Q_E 1.318, recirculating fraction 0.76, about 850 MW net electric, consumed here as boundary data |
| Delivery, efficiency, thermal | deterministic systems and thermal models | behind-the-meter delivery and schedule, the PUE lever algebra, the absorption-cycle and heat-pump balances, and the capacity-factor firming relation, evaluated in closed form |
| Learning surrogates | Q-learning dispatch; logistic-regression predictive maintenance | support the analysis without setting any headline number (dispatch recovers a low effective PUE; the classifier flags impending failure at an area under the ROC curve of 0.99) |

The heavy Monte-Carlo and sweep solves ran on a GPU high-performance-computing campaign, with the reduced-order and
closed-form gates cross-checked on an in-house HPC node. No hardware model or vendor is named, and no economic quantity
of any kind enters the computation. The upstream neutron-lean physics that admits demand-adjacent siting is fixed in the
series by the reference-code stack (nonlinear gyrokinetics with CGYRO, Monte-Carlo neutronics with OpenMC) and consumed
here as boundary data.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced models, with any method condition
  stated plainly (for example the Monte-Carlo availability model simulating finite repair crews and staggered
  maintenance, whose Tier-IV probabilities are the design-authoritative figures the closed form explains).
- **Closed-demonstrated**: the named retirement test has measured the criterion on operating hardware.

The availability, placement, efficiency, and heat results are closed-on-model by the named models. Operation of a full
fusion-powered facility at the service level is the demonstrated item (see the honest gate).

## The honest gate
1. **Fully islanded operation reaches about three nines, not four.** With no grid connection at all, a self-contained
   fleet has no external source to draw on during a coincident-outage tail, so the islanded availability ceiling is near
   99.9 percent, held with N+2 redundancy and battery storage. True four-nines availability uses a grid tie for
   ride-through, which is the same hybrid behind-the-meter-plus-grid topology the placement analysis independently
   recommends, so the constraint and its resolution are one design choice.
2. **A baseline N+1 fleet does not clear Tier-IV alone.** A 2000-hour-MTBF N+1 fleet clears 99.995 percent only 13
   percent of the time; the reliability requirement, an eight-fold longer MTBF or a second spare, is stated as an
   explicit, falsifiable number on the power module rather than left as an aspiration.
3. **The facility result inherits the frozen burner operating point.** The net-power and reject-heat budgets consume the
   companion burner power-balance papers (Q_E 1.318, recirculating fraction 0.76, about 850 MW net electric), which
   those papers carry in full.

## Firewall (public-safe by construction)
This package is the **public facility-integration evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information. No economic quantity of any kind appears anywhere in the record.
2. **Scope-level.** The burner (MetroVolt and Aegis) is the demand-adjacent power machine and carries the net-electric
   story; the breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The plug
   field is held distinct from the breeder centrepost. No supply-chain, blueprint, or roadmap content beyond the public
   canon timeline appears; economics is reported separately and is not part of this deposit. The product lines are named
   by function throughout.

`scripts/KFE-073_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the service-level targets, the Tier-IV attainment, the behind-the-meter comparison, the PUE lever
  stack, the absorption-cooling and heat-reuse balances, the capacity-factor firming and maintenance-exposure data are
  shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite relatedIdentifiers to the register, the MetroVolt burner, the HVDC interface, the
  power-delivery topologies, the islanded forward-base case, the neutron-lean siting case, and the direct converter; a
  human-readable KFE-073_RELATED.md.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).

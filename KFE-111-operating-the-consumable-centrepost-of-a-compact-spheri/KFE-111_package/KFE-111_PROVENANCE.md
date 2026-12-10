# Provenance & validation, KFE-111

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its gate
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced it and the
conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for example the 21.5 d swap makespan
with an 8.5 d thermal leg, the availability 0.578 and 0.634 rising to 0.586 and 0.643 with the merged-cadence credit, the
cartridge neutron life 0.21 and 0.46 fpy, the self-field pressure 113 MPa and governing von Mises 181 MPa at a 6x margin, and the
0.74 m inboard build against the 0.72 m envelope).

## How the evidence was produced
Each gate names the code that produced it. Three sub-models (outage, availability, geometry) are driven by the frozen register
quantities:

| Domain | Code | Role |
|--------|------|------|
| Neutron transport and cartridge life | OpenMC + ENDF/B-VIII.0 | three-dimensional constructive-solid-geometry inboard model; 1.2e8 source histories for the global balance and a dedicated centrepost scan (20 axial bins) for the fast-fluence and dpa profiles (9.84e24, 1.768e23, 1.054e23 n/m2/fpy) that set the attenuation length and cartridge life (BR-SX-12) |
| Centrepost structural and quench mechanics | three-dimensional finite element (sfepy / CalculiX class) | the governing von Mises (181 MPa), the self-field magnetic pressure (113 MPa at 16.84 T), the graded per-turn preload and winding strain against the reversible REBCO limit, the demountable-joint contact pressure, and the adiabatic quench MIITs and precursor timescales (BR-SX-16) |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | the frozen zero-dimensional anchors (Q, P_fus, I_p, cartridge life L), regression-locked to 19/19 anchors (BR-SX-16) |
| Cold-mass thermal cycle | stiff-ODE lumped capacitance | the 8.5 d thermal leg, integrated from a Debye specific heat and a Carnot-bounded refrigerator lift, calibrated to the frozen thermal anchor (BR-SX-18) |
| Availability and fleet RAMI | closed form + event-driven Monte-Carlo | the renewal-reward law A_0 = c_0 L / (L + c_0 T_o) and the binomial/staggered fleet statistics, cross-checked against a vectorised-NumPy event-driven fleet Monte-Carlo (1e4 to 1e5 replicas) that samples swap phases, PERT outage durations and unplanned trips (BR-SX-18) |

No sub-model is fit to a desired answer: the closed-form availability law takes only the frozen cartridge life, outage and
baseline capacity factor as inputs, and it reproduces the independently computed frozen availability bands to within the
merged-cadence credit. The neutron-transport and reliability Monte-Carlo stages ran on a GPU high-performance-computing campaign;
the finite-element structural and the cold-mass cooldown stages were evaluated on in-house verification nodes, so that no reduced
result enters the design record without a reference check. No hardware model or vendor is named, and no compute-cost figure is
reported here or anywhere in this deposit.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the quantity is reproduced on the frozen, independently re-run solver with any method condition stated
  plainly (for example the closed-form availability reproducing the independently computed frozen bands, a condition and not a
  caveat).
- **Closed-demonstrated**: the named confirming calculation has resolved the reduced model or measured the quantity.

A result is retired only by its named confirming analysis, never by a reduced model alone. Two bounded items are carried as
honest, named statements. First: the single open **geometry** item, an approximately 2 cm inboard-build overrun against the 0.72 m
envelope, closed by winding/structure re-optimisation or a modest geometry relief and not by shield thinning (which the
attenuation law shows would cost 24% of cartridge life); the structural and quench budgets already pass at 16.84 T, so it is a
build-thickness adjustment, not an open physics question. Second: the in-winding quench-precursor sensor requires a neutron-
tolerance qualification, tracked in the magnet-integrity companion and not on the operations critical path. Neither changes the
ranking of the operational levers.

## Firewall (public-safe by construction)
This package is the **public operations evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, machine, layer, domain, title and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content beyond the
   public canon timeline appears; economics is reported separately and is not part of this deposit. The on-axis field (8.0 T), the
   peak centrepost field (16.84 T) and the burner-line tandem-mirror plug (26.49 T) are kept as the distinct magnet systems they
   are, and the breeder centrepost and the burner plug coil are never conflated.

`scripts/KFE-111_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results scorecard,
  dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the swap critical path, the availability curve, the fleet coincidence statistics, and the
  shield and radial-build tables are shipped as CSV/JSON and rendered as figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the consumable-centrepost physics case, the centrepost life-limiter, the
  prognostics and remaining-useful-life companion, the REBCO radiation-tolerance study, the first-wall thermomechanics twin, and
  the register; a human-readable `KFE-111_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon verifier.

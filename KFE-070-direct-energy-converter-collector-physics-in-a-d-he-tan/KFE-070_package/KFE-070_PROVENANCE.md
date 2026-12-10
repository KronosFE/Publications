# Provenance & validation, KFE-070

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The converter anchors are the collector efficiency ladder (eta_dec 0.70 at
three stages, 0.83 at six, grid sub-efficiency 0.93, over the 428 keV, 34 percent end-loss spectrum and the 253 to 513
keV escaping-ion band; BV-10); the space-charge-limited grid optimum (ion decelerating potential 248.7 kV; MV-L1-A3);
the graded practical stage count and the throttling sweep (10 to 13 stages, eta_dec 0.70 to 0.687 over a six-fold
turndown; MV-CX-27); the HVDC-native grid path (three direct-DC stages against five to six AC, gross fraction 54.1
percent; MV-L1-A3, MV-L1-A6); the SiC dual-active-bridge stage (98.85 percent at 15.8 kHz, 3.0 points over a
solid-state-transformer path; MV-CX-04); the DC power quality (234 microfarads for one percent ripple, 4.9 millifarads
of hold-up; MV-CX-03); the traveling-wave comparison (about 51 percent at the 34 percent spread; AG-CX-12); the
electrode alloy and its formation energy (W48Ti33Cr10Ta4V4, -92 meV/atom, tantalum-free family -15; HX-19, BR-SXD-01,
BR-L2-A37); and the scope ladder (0.49 plant anchor, 0.56 model floor, 0.70 design value, 0.85 ideal ceiling; BU-SX-01).
The reference operating point the converter serves is Q_E 1.318, neutron fraction 5.44 percent, end-plug field 26.49 T,
D-3He proton 14.68 MeV (BU-L1-A1).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the converter:

| Domain | Code | Role |
|--------|------|------|
| Collector gaps and space charge | WarpX (LBNL / AMReX) electrostatic particle-in-cell | collector gaps, the Child-Langmuir space-charge limit, the virtual-anode threshold, and the Furman-Pivi secondary-emission model, over the measured end-loss spectrum; reproduces the analytic space-charge limit to discretisation error and conserves energy; eta_dec 0.70 at three stages, 0.83 at six |
| Electrode placement and scope ladder | KRONOS_TOOLKIT collector-efficiency quantiser | one-sided (floor) Lloyd-Max electrode-placement recursion on the measured spectrum; the residual loss falls as the inverse square of the stage count; forms the scope ladder and the throttling sweep |
| Electrode formation energy | Quantum ESPRESSO 7.3.1 plane-wave DFT (PBE) | 16-atom special-quasirandom-structure cell; converged against cutoffs and k-mesh; -92 meV/atom (tantalum-free family -15 meV/atom); cross-checks the machine-learning interatomic-potential screen that selected the alloy |
| HVDC-native interface | switched transient circuit model | single-phase-shift dual-active-bridge and DC-bus charge-balance sizing; 98.85 percent at 15.8 kHz; 234 microfarads for one percent ripple; benchmarked against the analytic dual-active-bridge transfer |
| Grid stage count | cascaded-conversion topology analysis | three direct-DC stages against five to six for the AC path |

The heavy particle-in-cell, density-functional and transient solves ran on a GPU high-performance-computing campaign; no
reduced result enters the converter record without a reference check against the published Venetian-blind and
beam-direct-converter record. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the module-level, single-periodic-cell nature of the particle-in-cell collector model,
  which resolves the space-charge and secondary-emission physics but is not a full collector-prototype beam bench).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The efficiency ladder, the space-charge-limited grid optimum, the throttling robustness, the HVDC-native interface and
the electrode formation energies are closed-on-model by the named solvers and cross-checked against the published
record. The collector-prototype beam bench that recovers the staircase efficiency on real hardware is carried as the
open item (see the honest gate).

## The honest gate
1. **A collector-prototype beam bench is not yet in hand.** The collector efficiencies are validated at module level in
   simulation, an electrostatic particle-in-cell model of a single periodic cell over the measured spectrum with the
   space-charge and secondary-emission physics resolved, and cross-checked against the published Venetian-blind and
   beam-direct-converter record. The one open confirming measurement is a collector-prototype beam bench that recovers
   the staircase efficiency on real hardware at the burner's potential and current density. Until that bench exists, the
   plant is deliberately anchored at 0.49, below the model floor of 0.56, so the design carries margin against the
   converter rather than depending on its best case. This is a single, honest gate, and it does not move the frozen
   anchors.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information.
2. **Scope-level.** The burner (Aegis and MetroVolt) is the power machine that recovers its output by direct conversion;
   the breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The end-plug
   field is held distinct from the breeder centrepost throughout; no converter result borrows a centrepost number. No
   supply-chain, blueprint, or roadmap content beyond the public canon timeline appears; economics is reported separately
   and is not part of this deposit. The product lines are named by function throughout.

`scripts/KFE-070_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the collector efficiency ladder, the scope ladder, the end-loss spectrum, the grid-path stage
  comparison and the throttling sweep are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the MetroVolt housing, the direct-energy-conversion
  overview, the converter-architectures comparison, the HVDC-native interface, the recirculation-resolved Q_E closure,
  the electrode alloy family, and the control suite; a human-readable `KFE-070_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).

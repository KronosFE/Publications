# Provenance & validation, KFE-075

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions under which it holds. The burner operating point carried to the bus is the engineering gain
(Q_E 1.318), the direct-conversion fraction (0.49) and the parasitic-neutron fraction (5.44 percent), outputs of the
reduced-order tandem-mirror power balance (BU-CX-01). The four power-delivery anchors are: the source-to-chip cascade
(DEC-direct 88.39 percent vs SST-fed 85.43 percent, plus 2.96 points with one fewer stage) and the dual-active-bridge
optimum (f-star 15.81 kHz, eta_DAB 98.85 percent), gate MV-CX-04; the grid-forming nadir (49.373 vs 49.900 Hz, plus
0.527 Hz on a 6 percent generation-loss event on a 1 GVA island, H 3 s), gate MV-CX-10; the DC-bus fault bound (316.2 kA
undamped peak at 248 microseconds, 4.0 kA let-through at a 2 microsecond solid-state breaker, 1.3 percent of the peak;
source fault 3 kA vs grid 50 kA, 17 times lower), gate MV-CX-05; and the ride-through sizing (2.5 t critical and 3.3 t
black-start vs 12.5 t full-IT at 200 Wh/kg), gate MV-CX-25. The mirror plug (26.49 T) and the breeder centrepost
(16.84 T) are distinct magnets (KX-L1-A15).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the power-delivery study:

| Domain | Code | Role |
|--------|------|------|
| Cascade and DAB optimum | KRONOS_TOOLKIT closed-form cascade and loss-optimum module | multiplicative conversion cascade (DEC-direct vs SST-fed) and the arithmetic-geometric-mean dual-active-bridge loss optimum (conduction, switching, magnetic); the efficiency curve sampled on 600 log-spaced points 0.4 to 200 kHz |
| Swing dynamics | KRONOS_TOOLKIT electromagnetic-transient-class circuit-and-control solver | three-state swing equation (frequency deviation, governor, fast-frequency response) by explicit forward Euler at a 1 ms step over 8 s; nadir, rate-of-change-of-frequency and analytic arrest cross-checks |
| Fault transient | KRONOS_TOOLKIT analytic LC and action-integral module | undamped series-LC discharge, let-through on the inductance-limited ramp, and the action integral by closed form and 500-point trapezoidal quadrature |
| Energy sizing | KRONOS_TOOLKIT algebraic energy-time map | stored energy E = Pt and mass m = E/rho_E across the minutes band for three load levels |
| Design-space exploration | GPU array / automatic-differentiation sweep (CuPy / JAX) | four ensembles of order 1e4 to 1e5 evaluations bounding the robustness of each anchor; reverse-mode automatic differentiation for the DAB optimum and nadir sensitivities |

The reduced-order deterministic anchors and analytic cross-checks ran on an in-house HPC digital-twin node (56-thread,
768 GB); the design-space exploration ran on a GPU high-performance-computing platform. No hardware model or vendor is
named, and no economic quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the one-dimensional swing model of the island frequency, or the undamped-envelope LC
  fault model).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The SST-redundancy cascade and DAB optimum, the grid-forming nadir, the DC-bus fault bound and source-fault comparison,
and the ride-through sizing are closed-on-model by the named solvers. The full-IT ride-through, the dual-active-bridge
absolute efficiency and the weak-grid grid-forming certification are carried as open items (see the honest gate).

## Verification
Three layers back the results: (a) every numerical integrator is cross-checked against a closed-form reference, the DAB
optimum against the arithmetic-geometric-mean, the LC action integral against both trapezoidal quadrature and its cubic
small-time limit (both give 10.666 A^2 s at a 2 microsecond clearing time), and the swing nadir against step-refinement
and the analytic arrest (49.885 Hz); (b) each figure asserts, at plot time, that its curve reproduces the archived
register anchor; (c) step-halving shows the nadir stable to better than 0.1 mHz across a 20-times range of time step
(49.37304 to 49.37292 Hz following; gain 0.52705 to 0.52713 Hz), so the reported three-decimal nadir is grid-independent.

## The honest gate
1. **The full-IT ride-through is not carried, by choice.** Holding the entire 30 MW IT load through a five-minute event
   would need a 12.5 t battery (MV-CX-25); the design sheds gracefully to the 2.5 t critical set while non-critical
   compute checkpoints or pauses. This is a workload-orchestration decision, not a physical limit, and the full-IT mass
   scales linearly with the assumed restart time.
2. **The dual-active-bridge absolute efficiency is a representative model.** The loss coefficients are a representative
   silicon-carbide megawatt-class model, not a measured converter, so while f-star is robust (it depends only on the
   coefficient ratio) the absolute eta_DAB carries about plus or minus 0.3 points (MV-CX-04).
3. **The grid-forming nadir ordering, not the exact number, is the robust claim.** The swing model uses lumped,
   representative island parameters, so the robust claim is the ordering (a fast fast-frequency response raises the nadir
   above load-shed), confirmed across the GPU ensemble, rather than the exact 0.527 Hz; a full weak-grid, multi-inverter
   impedance-based small-signal certification is a follow-on (MV-CX-10).

## Firewall (public-safe by construction)
This package is the **public power-delivery evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing and
   financials are dropped; only serial, domain, title and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing platform"), with no hardware model or vendor named and no compute-cost
   information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The burner (Aegis and MetroVolt) is the power machine and carries the net-electric story; the breeder
   (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The burner and breeder
   magnets are held distinct throughout; the mirror plug (26.49 T) and the breeder centrepost (16.84 T) are two different
   magnets in two different machines. No supply-chain, blueprint or roadmap content appears; economics, siting and
   service-level content are separate and are not part of this deposit. The product lines are named by function
   throughout.

`scripts/KFE-075_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the dual-active-bridge efficiency curve, the conversion cascade, the grid-forming swing trajectories,
  the step-refinement convergence, the LC-fault transient and its let-through, and the ride-through energy and mass
  sizing are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the MetroVolt burner closure, the direct converter,
  the collector-physics study, the islanded forward-base study, the data-center integration companion, the DEC-to-load
  interface it continues, and the real-time control suite; a human-readable `KFE-075_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative author of the deposit record (P. I. Ford).

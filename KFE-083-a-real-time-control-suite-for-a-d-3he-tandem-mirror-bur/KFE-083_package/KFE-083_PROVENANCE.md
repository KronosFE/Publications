# Provenance & validation, KFE-083

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the electric gain Q_E = 1.318 at eta_DEC = 0.70 (design basis; 0.49 floor), the DCLC marginal warm-fill f_w* = 5.9% against the 6.25%
target, the AIC branch at gamma/omega_ci ~ 0.037, the alpha-channeling recovery up to 195 MW over a 40 to 110 MW antenna
window, the mirror ratio R_m = 4.607 with loss-cone half-angle 27.77 degrees, and the 40,000-sample Monte-Carlo
Q_E = 1.317 +/- 0.14 with P(Q_E > 1) = 1.0).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the burner control suite:

| Stage / domain | Code | Role |
|----------------|------|------|
| Kinetic microstability | WarpX | particle-in-cell; DCLC marginal warm-fill f_w* = 5.9% (BU-L2-A5) and the residual AIC branch gamma/omega_ci ~ 0.037, flat across f_w 0 to 10% (BU-L2-A7), corroborated by an independent audit (AG-CX-07, four points, R2 at least 0.987) |
| RF and Fokker-Planck kinetics | reduced 2D Fokker-Planck + ICRF (GENRAY/CQL3D lineage) | alpha-channeling balance; up to 195 MW returned to the ions for a 40 to 110 MW plug-localised antenna at T_eff ~ 57 keV (BU-L2-A8) |
| Direct conversion and power balance | KRONOS_TOOLKIT tandem-mirror power-balance + direct-converter modules | eta_DEC-to-Q_E dispatch (Q_E = 1.318 at eta_DEC = 0.70, 0.49 floor, break-even at 0.53) and the recirculation-limited load-following (BU-L1-A10, MV-L1-A1/A2) |
| Global uncertainty quantification | KRONOS_TOOLKIT uncertainty + mirror-solver modules | 40,000-sample global Monte-Carlo; Q_E = 1.317 +/- 0.14, P(Q_E > 1) = 1.0, central-cell beta dominant (0.93) (KX-L1-A5-BU) |
| Real-time control | KRONOS-CTRL | receding-horizon model-predictive controller; control-barrier projection (3000 of 3000 unsafe actions intercepted, zero escapes over 150,000 steps); neural-Lyapunov input-to-state-stability certificate; graph-neural-network virtual-sensor mesh; conformal abstention and out-of-distribution authority-throttle |
| Twin orchestration | KRONOS_TOOLKIT (KODEX) | the reduced-order design-point and anchor set the controllers linearise |

The anchoring physics ran on a GPU high-performance-computing campaign; the reduced-order model, the analytic monitors,
the out-of-distribution score and the control-barrier projection run on an in-house digital-twin node, so the fast
protective loops never contend with the training fleet. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the reduced two-dimensional Fokker-Planck form of the alpha-channeling balance, the
  one-dimensional velocity-hybrid plug of the microstability runs, the pre-registered status of the closed-loop
  controller acceptance bars).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The plug operating point is established by the particle-in-cell microstability runs (BU-L2-A5, BU-L2-A7) and the
sloshing/ambipolar shaping; the alpha-channeling target by the reduced Fokker-Planck plus ICRF analysis (BU-L2-A8); the
electric gain by the direct-conversion dispatch and the recirculation-resolved power balance (BU-L1-A10, MV-L1-A1); the
robustness by the 40,000-sample Monte-Carlo (KX-L1-A5-BU); and the geometry by the single-cell mirror anchors
(SC-BU-1/2). The residual AIC closure and the hardware-in-the-loop controller confirmation are carried as open items
(see the honest gate).

## The honest gate
1. **The one open plug gate: residual AIC.** Particle-in-cell verification (BU-L2-A7, corroborated by AG-CX-07) shows
   that the warm-fill which stabilises the DCLC loss-cone mode does not quench the anisotropy-driven Alfven ion-cyclotron
   branch, which sits at gamma/omega_ci ~ 0.037, flat across f_w 0 to 10% and independent of warm-fill. This residual AIC
   activity is a distinct control caveat, not a showstopper. It is owned by the sloshing-ion (BU-003) and sloshing-angle
   (BU-018) controllers, which shape the plug's perpendicular anisotropy to hold it down, and its closure is a registered
   follow-on.
2. **Pre-registered controllers, reproduced anchors.** The closed-loop controller results are, at this stage,
   pre-registered targets built to the reproduced physics anchors; the anchors are frozen and independently re-run, but
   the controllers' hardware-in-the-loop confirmation (closed-loop stability, disturbance rejection, zero clamp trips) is
   the gate to full runtime authority. Two architectural caveats are stated plainly: the virtual-sensor mesh assumes the
   surviving channels span the state, a failure mode the out-of-distribution monitor is designed to flag; and the
   conformal coverage guarantee is only as honest as the exchangeability of its calibration set with the runtime
   distribution, which is why the loop hands authority back to the deterministic floor out of distribution.

## Firewall (public-safe by construction)
This package is the **public physics and control evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute
   descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor
   named and no compute-cost information.
2. **Scope-level.** The burner is named by function; its electric gain Q_E = 1.318 is the frozen recirculation-resolved
   operating point, not a grid-scale net-power claim. No supply-chain, blueprint, or roadmap content beyond the public
   canon timeline appears; economics is reported separately and is not part of this deposit. The quantum frontier is
   stated with fault-tolerant resource estimates (an offline HHL-class plug-equilibrium solve at order 1e17 T-gates),
   with no real-time quantum advantage claimed this decade.

`scripts/KFE-083_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the controller suite, the microstability window, the converter-dispatch sensitivity,
  the alpha-channeling recovery, the global Monte-Carlo, and the latency allocation are shipped as CSV/JSON and rendered
  as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the burner plug / converter /
  load companions, the control-stack companions (certified clamp, maturity gating, neural equilibrium, coupled twins,
  model-predictive burn control, conformal abstention, out-of-distribution gating), and the AI-and-quantum programme; a
  human-readable `KFE-083_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative author list of the deposit record (P. I. Ford and G. L. Kulcinski).

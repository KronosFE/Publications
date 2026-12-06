# Provenance & validation, KFE-094

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point
(I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0,
triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T). The backbone anchors are the certified
control-barrier QP clamp (unclamped peak normalised beta 4.20 with 50/100 violations against a clamped maximum 3.500
with 0/100 violations, barrier minimum +0.000, command band 1.06 to 1.25, gain alpha 2.0 s^-1, stored energy 16.06 MJ,
confinement time 0.358 s, design-point normalised beta 1.53; KX-L1-A13), the reduced-basis kinetic solve (relative error
4.7e-3 at rank 4, 2.9e-6 at rank 8, 2.2e-10 at rank 16, rank-8 storage fraction 0.1875 ~ 0.19; KX-L1-A16), the coupled
setpoint window (I_p in [8.779, 9.656] MA; upper edge at the 18.85 dpa/fpy centrepost ceiling, lower edge at q95 3.3;
tritium floor 1.87 kg/yr non-binding against a minimum 3.17; KX-L1-A21), and the adjoint-sensitivity verification
(adjoint and finite-difference gradients agree to better than 1e-3 in the infinity norm, finite-difference error
minimised near 1e-8; SH-032, SH-184). The 19/19 frozen design-point regression (Q 3.076326, I_p 9.656 MA) remained
intact across the campaign.

## How the evidence was produced
Each anchor names the code that produced it. The two-tier compute separates hard real-time execution from the
accuracy-setting numerics.

| Domain | Code | Role |
|--------|------|------|
| Certified QP clamp | in-house real-time FPGA / edge rig | the scalar barrier projection; the within-period latency budget is enforced sim-to-sim; the QP kernel the productized solver targets |
| Reduced-basis solve | batched truncated / randomised singular value decomposition (Halko-Martinsson-Tropp) | the POD-Galerkin basis of the 128x64 Bhatnagar-Gross-Krook operator, mapped to GPU tensor cores |
| Adjoint sensitivity | reverse-mode automatic differentiation of the differentiable surrogates | exact gradients at a cost independent of the parameter dimension; verified against finite differences |
| Setpoint constraints | FreeGS-class free-boundary equilibrium; OpenMC with DAGMC CAD-faithful neutronics | the q95(I_p) map and the centrepost neutron-fluence / displacement-per-atom ceiling |

The reduced-order transport surrogate is validated against nonlinear-gyrokinetic ground truth from CGYRO and the
quasilinear neural-network transport baseline used across the series; the differentiable flux and equilibrium operators
the adjoint engine differentiates are the DeepONet / Fourier-neural-operator surrogates qualified in the companion
neural-operator paper. General-purpose multivariable realisations of the composite QP use operator-splitting (OSQP) or
parametric active-set (qpOASES) solvers, both division-free after an initial factorisation and suited to the real-time
rig. The reduced-basis, adjoint and setpoint solves ran on a GPU high-performance-computing campaign. No hardware model
or vendor is named, and no economic quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / constructed**: the criterion holds on the frozen, independently reproduced kernels (the certified QP
  clamp, the reduced-basis convergence, the setpoint window, and the adjoint finite-difference check), or is a
  demonstrated architectural property (the hard real-time latency budget and the within-period acceptance gating).
- **Acceptance-gated / engineering-sequence**: the full-plant multivariable solvers are built to the demonstrated
  kernel patterns and gated by the within-period acceptance tests of the backbone table; bridging from the demonstrated
  kernels to the full plant is the engineering sequence, not an in-scope claim.

Reproducibility is enforced by frozen random seeds and a byte-for-byte provenance record: the 19/19 frozen design-point
regression (Q 3.076326, I_p 9.656 MA) remained intact across the campaign, and the reduced-basis storage fraction and
the setpoint window edges are computed exactly from the frozen anchors.

## The honest gate
1. **The demonstrated kernels are at the reduced-model level.** The control-barrier clamp is a one-dimensional,
   design-point-anchored surrogate of the normalised-beta power-balance dynamics, and the reduced-basis result is on a
   canonical 128x64 Bhatnagar-Gross-Krook test problem rather than the full six-dimensional gyrokinetic field. The
   full-plant solvers are built to these patterns and gated by the within-period acceptance tests.
2. **Scalar to multivariable.** The closed-form scalar clamp generalises to the multivariable QP only under the standard
   assumption that the safety-critical constraints remain of relative degree one; higher-order barrier constructions
   relax this at additional cost. The multivariable program is a standard convex QP solvable by operator-splitting or
   active-set solvers at the required rate.
3. **Advisory versus enforcing.** The setpoint governor and the reference governor are advisory and clamp-gated: their
   proposals are the desired command of the composite program, never a direct actuation, so the certified QP remains the
   last arbiter below the sub-millisecond boundary. The offline static window is chosen by a surrogate Bayesian optimizer
   that is explicitly barred from safety-critical online decisions.

## Firewall (public-safe by construction)
This package is the **public optimization-backbone evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is the machine the backbone is anchored to, with a fuel mission and no
   net-electricity claim; the same four engines close the loop on the separate D-3He tandem-mirror burner, which carries
   its own frozen anchors (engineering gain 1.318, neutron fraction 5.44 percent, plug field 26.49 T). The breeder
   centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct throughout; no backbone result borrows a
   plug-coil number. No supply-chain, blueprint, or roadmap content beyond the public canon timeline appears; economics,
   siting and service-level content are reported separately and are not part of this deposit. The product lines are named
   by function throughout.

`scripts/KFE-094_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the certified-QP clamp trace, the reduced-basis convergence, the coupled setpoint window, the adjoint
  finite-difference check, the latency budget and the backbone components are shipped as CSV/JSON and rendered as inline
  figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the AI and quantum-control foundation, the
  negative-triangularity confinement anchor, the certified control-barrier safety filter, the neural-operator flux
  surrogates, the model-predictive burn controller, and the runtime-assurance boundary; a human-readable
  `KFE-094_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative author of the deposit record (P. I. Ford, single author).

# Provenance & validation, KFE-089

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point
(I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0,
triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T). The causal-and-explanatory anchors are the
certified intervention (normalised-pressure barrier 3.500; certified window u in [1.061, 1.250], actuator floor 0.5;
0 of 100 clamped crossings at h_min +0.000 against 50 of 100 and peak 4.200 at h_min -0.700 unclamped; design-point
reproduction at normalised pressure 1.532, stored energy 16.06 MJ, confinement time 0.358 s; KX-L1-A13), the equilibrium
operator the attributions are read from (RMS psi 0.139 percent of range vs free-boundary, operator residual 0.32 percent,
maximum 4.39 percent; inference 0.87 ms, 2877x; prior 1.79 percent; KX-L1-A11), the attributable graph-network state
estimator (AUC 0.980 above 0.917 strain-rate and 0.977 magnetization; TPR 0.729 at 1 percent FPR; fused 0.992 reproduced
0.99166 vs 0.99165; KX-L1-A12, KX-L1-A20), and the population-level Sobol attribution with its calibrated ensemble
(H_98 S1 0.885 / S_T 0.905 = 88.5 percent of the breeder-Q variance; T_i0 0.116 / 0.184; breeding ratio 0.628 / 0.685;
40,000 samples, mean Q 3.847, band 1.34 to 8.51 containing 3.076, H_98 posterior 1.007 plus or minus 0.030; KX-L1-A5).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the causal-and-explanatory layer:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary reference | FreeGS / FreeGSNKE free-boundary Grad-Shafranov solvers | reference equilibria the physics-informed operator is scored against |
| Equilibrium surrogate and attributions | automatic-differentiation framework (physics-informed operator and graph estimator) | Grad-Shafranov residual and the Jacobians of the attribution by reverse-mode automatic differentiation; RMS psi 0.139 percent, residual 0.32 percent, inference 0.87 ms |
| Transport reference | CGYRO gyrokinetic transport | defines the transport the flux surrogate emulates |
| Neutronics | OpenMC on CAD-faithful geometry | the 14 MeV source geometry consumed by the neutronics twin |
| Global sensitivity and uncertainty | Saltelli / Sobol estimator (Kronos reduced-order toolkit) | first- and total-order indices on the 40,000-sample ensemble |
| Certified intervention | barrier quadratic program and analytic self-consistency monitors | the closed-form projection of the single-constraint QP on the reduced pressure surrogate |

The barrier quadratic program and the analytic self-consistency monitors run on the in-house HPC digital-twin node so the
fast protective loop never contends with the training fleet. The heavy training and sweep solves ran on a GPU
high-performance-computing campaign. No hardware model or vendor is named, and no economic quantity is computed anywhere
in the pipeline. All runs use a fixed random seed (20260726) for byte-level reproducibility.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / constructed**: the criterion holds on the frozen, independently reproduced solves (the certified
  intervention, the equilibrium operator, and the attributable state estimator), or is constructed on a demonstrated
  object (the per-decision attribution, which is complete by construction on the differentiable mechanism, and the causal
  reading of the safety bow-tie, which is the truncated factorisation applied to the safety graph).
- **Acceptance-gated target**: the named retirement test has not yet measured the criterion on hardware. The confirming
  step is a hardware-in-the-loop audit that replays live decisions against as-built diagnostics; whole-set
  Hamilton-Jacobi reachability and a Simplex runtime-assurance layer are the defined assurance-grade rungs above the
  demonstrated per-step forward invariance.

Reproducibility is enforced by a fixed seed (20260726), deterministic splits, and a cross-implementation reproduction:
the fused matched filter, re-derived independently for KX-L1-A12, reproduces the KX-L1-A20 fused AUC to five significant
figures (0.99166 versus 0.99165).

## The honest gate
1. **Reduced-order, design-point-anchored fidelity.** The interventions are validated against the twin and the
   attributions against the mechanisms they explain, all at reduced-order: the normalised-pressure dynamics are a
   one-dimensional surrogate anchored at the design point, and the state-estimator ROC is computed on synthetic signals.
2. **The hardware-in-the-loop audit.** The one confirming step replays live decisions against as-built diagnostics and
   checks each logged attribution against the mechanism that produced it. It is a defined rung of the verification
   pyramid, above unit tests, per-version model validation and layer integration, below staged commissioning and the
   first-of-a-kind operation at which gain is validated on hardware, and it reuses the demonstrated benches unchanged.
3. **Advisory authority until the audit.** The per-decision explainer runs now at twin-testable maturity on the campaign;
   until that audit is complete it is carried at advisory authority, not command. Because the mapping from acceptance
   criteria to authority is explicit, the route from the demonstrated subsystems to a fully auditable autonomous
   controller is a defined, testable sequence.

## Firewall (public-safe by construction)
This package is the **public causal-and-explanatory evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is the machine this control layer serves, a neutron source with a fuel mission
   and no net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine that shares the causal template
   with a distinct magnet set. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct
   throughout; no breeder result borrows a plug-coil number. No supply-chain, blueprint, or roadmap content beyond the
   public canon timeline appears; economics, siting and service-level content are reported separately and are not part of
   this deposit. The product lines are named by function throughout.

`scripts/KFE-089_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the certified intervention, the equilibrium accuracy, the detector ROC, the Sobol attribution and the
  calibrated posterior are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the AI and quantum-control foundation, the
  negative-triangularity confinement result, the certified control-barrier filter, the maturity-gated authority
  principle, the equilibrium and flux surrogates, the four-coupled-twin architecture, the calibrated-uncertainty and
  safe-reinforcement-learning layers, and the diagnostic-suite state estimator; a human-readable `KFE-089_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** single author, P. I. Ford, resolved to the authoritative author of the deposit record.

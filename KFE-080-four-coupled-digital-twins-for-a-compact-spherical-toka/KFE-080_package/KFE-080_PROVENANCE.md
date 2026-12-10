# Provenance & validation, KFE-080

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the Grad-Shafranov fitted order of 1.97 with the relative RMS psi falling from 2.9e-3 to 8.3e-5, the
co-simulation energy-defect order of 0.94, the ensemble coverage inside a 3% band at 256 members, the fused
quench-precursor AUC 0.992 with a true-positive rate of 0.857 at 1% false-positive, and the in-winding NV sensitivity of
0.189 pT per root hertz with a per-shot signal-to-noise ratio of order 1e9).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the coupled-twin architecture:

| Stage / domain | Code | Role |
|----------------|------|------|
| Equilibrium convergence | five-point Delta-star operator | conservative free-boundary Grad-Shafranov discretisation scored against a manufactured solution; fitted order 1.97, clears the 0.5% bar |
| Equilibrium cross-check | FreeGS / FreeGSNKE | independent free-boundary Grad-Shafranov solver the learned equilibrium operator is scored against |
| Co-simulation | KRONOS_TOOLKIT orchestrator | multi-rate waveform-relaxation scheme and the energy and flux conservation gates; closed Hamiltonian energy-defect test, order 0.94 |
| Uncertainty | ensemble-Kalman assimilation | calibrated credible intervals; Monte-Carlo coverage experiment inside a 3% band at 256 members |
| Gyrokinetic ground truth | CGYRO | the held-out gyrokinetic set the learned flux operator is scored against |
| Neutronics | OpenMC | the neutronics twin's source, breeding (TBR about 1.42) and shutdown-dose maps on CAD-derived geometry |
| Learned operators | DeepONet / Fourier neural operator | the flux and equilibrium operators the controller linearises; pre-registered acceptance (flux NRMSE below 5%, RMS psi below 0.5%) |
| Magnet twin | quadrature fusion + NV-diamond model | the demonstrated exemplar: fused quench precursor (AUC 0.992) and in-winding NV magnetometry (0.189 pT per root hertz) |

The gyrokinetic and operator training ran on a GPU high-performance-computing campaign; the reduced-order and analytic
layers, the self-consistency monitor and the orchestrator ran on a separate in-house node, so the fastest protective
loops never contend with the training fleet. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on a controlled numerical experiment or a frozen, independently reproduced
  twin-synthetic result, with any method condition stated plainly (for example the twin-synthetic status of the magnet
  ROC study, the pre-registered status of the learned-operator and self-consistency bounds).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware (for the magnet twin, a
  coil-prototype hardware-in-the-loop bench).

The equilibrium discretisation (SH-031, C2), the conservation gate (SH-096, C4) and the ensemble coverage (SH-027/095,
C3) are demonstrated by controlled numerical experiments; the fused quench precursor (KX-L1-A20), the NV-diamond sensor
model (KX-L1-A22) and the two-magnet margin map (KX-L1-A15) are demonstrated at twin-synthetic fidelity. The learned
flux and equilibrium operators, the self-consistency monitor, the reduced-order fast loop, and the multi-horizon and
counterfactual tiers are carried as pre-registered targets, and the in-winding NV neutron tolerance as the one open
engineering item (see the honest gate).

## The honest gate
1. **Demonstrated core and exemplar, pre-registered twins.** The numerical core and the magnet twin are demonstrated; the
   remaining learned flux and equilibrium operators are pre-registered targets built to the demonstrated pattern (flux
   NRMSE below 5%, equilibrium RMS psi below 0.5%), as are the self-consistency monitor (zero false trips, detection
   within one tick), the reduced-order fast loop, and the multi-horizon and counterfactual tiers.
2. **The one open engineering item.** The in-winding NV sensor's neutron tolerance is open: the analytical sensitivity
   assumes an ensemble dephasing time and contrast that will degrade under the high background field, cryogenic operation
   and neutron irradiation of the diamond. The registered mitigation (KFE-CF-SH-037) is shielded siting, a replaceable
   sensor cartridge, and a model-fusion backup that retains precursor AUC at or above 0.95 with the NV channel degraded
   by up to 39-fold, so the protective function survives even a heavily degraded sensor.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   shadowed machine is the Hyperion breeder, named by function; the separate burner product's plug coil is named only to
   keep the two magnets distinct.

`scripts/KFE-080_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the Grad-Shafranov convergence sweep, the multi-rate energy defect, the ensemble
  coverage curves, and the fused quench-precursor ROC are shipped as CSV/JSON and rendered as figures regenerated from
  data.
- **Interlinking:** DataCite relatedIdentifiers to the register, the breeder platform, the companion neural equilibrium
  operator and flux surrogate (the MHD and transport channels), the model-predictive controller, the safety-clamp and
  maturity-gated authority records, the calibrated-abstention record, the plasma diagnostic suite, and the AI-and-quantum
  programme; a human-readable KFE-080_RELATED.md.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative author list of the deposit record (P. I. Ford and G. L. Kulcinski).

# Related records, KFE-079

This record is the **transport channel** of the Kronos predictive control twin: a learned flux operator that returns the
turbulent-transport response of the Hyperion breeder at control latency, anchored to a native gyrokinetic spectrum,
differentiable end-to-end, and guarded by a manifold-abstention monitor. It demonstrates a closed-form reduced surrogate
that already clears the accuracy and latency targets and sets the acceptance-gated path to a full-profile neural
operator. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control, and a Resource-Honest Quantum Frontier | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-078 | Sub-Millisecond Neural Equilibrium Reconstruction Robust to Sensor Dropout | cross-cutting | 10.5281/zenodo.24546903 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | cross-cutting | 10.5281/zenodo.24546907 |
| KFE-081 | Model-Predictive Burn Control Inside a Certified Safe Envelope | cross-cutting | 10.5281/zenodo.24546908 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction, and Abstention for Safety-Critical Fusion Control | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-086 | Out-of-Distribution Detection and Epistemic Gating for Autonomous Fusion Control | cross-cutting | 10.5281/zenodo.24546916 |
| KFE-105 | Two-Code Cross-Validation of Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546949 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Is anchored to** KFE-105 (two-code cross-validation): the quasilinear TGLF that the demonstrated surrogate is
  anchored through is confirmed against the nonlinear CGYRO result there, so the reduced tier is the reduced image of the
  same marginal-stability physics the nonlinear code resolves.
- **Shares its latency measurement with** KFE-078 (sub-millisecond neural equilibrium reconstruction): the companion
  physics-informed equilibrium operator that returns a solver-grade flux map in 0.87 ms at 0.139% RMS error is the
  measured source of the control latency this record reports.
- **Is the transport channel of** KFE-080 (four coupled digital twins): the surrogate slots directly beneath the coupled
  digital-twin architecture of the breeder as its transport channel.
- **Feeds** KFE-081 (model-predictive burn control): the differentiable operator hands the reference-governor and
  model-predictive controller a local linear model, the Jacobian, on the fly rather than a finite-difference sweep.
- **Shares its abstention discipline with** KFE-084 (calibrated uncertainty, conformal prediction and abstention) and
  KFE-086 (out-of-distribution detection and epistemic gating): the manifold-distance and conformal guards that hand
  authority back to a deterministic floor are the same calibrated-abstention discipline, recorded as a machine-readable
  extrapolation ledger.
- **Is part of** KFE-007 (AI and quantum computing for fusion): this emulator is the transport channel of the broader
  Kronos AI-and-quantum control programme.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A12, BR-L2-A12, BR-L2-A18,
  BR-L2-A18b, BR-L2-A18c, BR-L2-A1/A13, BR-L1-A11, KX-L1-A11) are frozen register anchors.
- **Serves** KFE-002 (the breeder platform): the Hyperion breeder is the machine whose transport this twin channel
  emulates at control latency.

## Breeder and burner
The machine emulated here is the deuterium-tritium **breeder** (Hyperion). It is treated function-first as a breeder and
makes no net-electricity claim; the demonstrated surrogate is a transport emulator for its control twin, not a power
statement.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (CGYRO for the linear-gyrokinetic spectrum; TGYRO for the flux-driven integrated solve; TGLF for the quasilinear
cross-check; FreeGS/FreeGSNKE as the free-boundary equilibrium reference; the degree-three ridge operator as the
demonstrated reduced flux surrogate; and a DeepONet/Fourier-neural-operator build as the target full-profile flux
operator).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546906
- Edition front door: https://www.kronosfusionenergy.com/publications

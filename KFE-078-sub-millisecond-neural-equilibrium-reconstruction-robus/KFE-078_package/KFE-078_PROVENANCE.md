# Provenance & validation, KFE-078

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point
(I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0,
triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T), the frozen configuration of the companion
free-boundary equilibrium and ideal-MHD stability case. The reconstruction anchors are the equilibrium accuracy (RMS psi
0.139 percent of range vs FreeGS, operator residual 0.32 percent, maximum 4.39 percent; inference 0.87 ms, 2877x; prior
1.79 percent; KX-L1-A11), the virtual-sensor mesh and precursor detection (NRMSE 0.396 against linear 0.384 and 0.354;
learned AUC 0.980, fused 0.992, TPR 0.852 at 1 percent FPR, reproduced 0.99166 vs 0.99165; KX-L1-A12, KX-L1-A20), the
lead time (47.2 ms vs 2.6 ms, SNR 3.38 from 2.00 and 2.78; KX-L1-A20), the in-winding NV channel (0.189 pT Hz^-1/2,
125 kHz, 28.03 GHz/T, quench step 100 mT at SNR about 1.5e9; KX-L1-A22), the radiation retention (fused AUC at or above
0.95 to 39x; SH-037), and the uncertainty envelope (40,000 samples, mean Q 3.847, band 1.34 to 8.51, mean P_fus 85.5 MW,
H98 correlation 0.60; conformal 90 percent operating point; KX-L1-A5, KX-L1-A14).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the reconstruction:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary reference | FreeGS-family free-boundary Grad-Shafranov solver | ground-truth equilibria on the 129x129 grid; the about 2.5 s solve the surrogate replaces |
| Equilibrium surrogate | PyTorch physics-informed neural surrogate | Fourier-feature embedding; Grad-Shafranov residual and field derivatives by reverse-mode automatic differentiation; RMS psi 0.139 percent, residual 0.32 percent, inference 0.87 ms |
| Virtual-sensor mesh and detector | PyTorch message-passing graph estimator; NumPy/SciPy matched filter | seeded-dropout objective; state reconstruction and the fused strain-rate / magnetization precursor; ROC/AUC analysis |
| In-winding quantum channel | analytic NV shot-noise model (NumPy/SciPy) | sensitivity, bandwidth, quench-step SNR and the radiation-retention curve |

The broader reference ecosystem (CGYRO and GENE for gyrokinetic transport, NIMROD for extended MHD, OpenMC with DAGMC for
CAD-faithful neutronics) supplies the high-fidelity training data and the independent cross-checks. The heavy training and
sweep solves ran on a GPU high-performance-computing campaign. No hardware model or vendor is named, and no economic
quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / constructed**: the criterion holds on the frozen, independently reproduced solves (the equilibrium
  accuracy, physical consistency, latency and precursor-dominance criteria), or is constructed on a demonstrated envelope
  (the split-conformal coverage and the epistemic gate, built on the 40,000-sample uncertainty envelope).
- **Acceptance-gated target**: the named retirement test has not yet measured the criterion on hardware (the radiation
  retention to 39x, SH-037, and the dropout-robustness bar, SH-043).

Reproducibility is enforced by a fixed seed (20260726), deterministic train/validation splits, and a
cross-implementation reproduction: the fused matched filter, re-derived independently for KX-L1-A12, reproduces the
KX-L1-A20 fused AUC to five significant figures (0.99166 versus 0.99165).

## The honest gate
1. **A single-configuration reconstruction.** The surrogate is demonstrated at the frozen breeder operating point; the
   parametric generalisation across poloidal beta, plasma current and shape (so that one trained network reconstructs the
   equilibrium along a trajectory rather than at a point) is the open modelling item. It follows the same Fourier-feature,
   physics-informed recipe and the same C1 to C3 acceptance gates.
2. **The mesh reconstruction result, stated plainly.** On a jointly-Gaussian synthetic field with eight sensors the mesh
   NRMSE 0.396 matches but does not beat linear interpolation (0.384) and the ridge / linear-MMSE floor (0.354), because
   for a jointly-Gaussian field linear-MMSE is provably optimal and Nyquist aliasing sets an irreducible floor. The mesh's
   advantage is reserved for the non-Gaussian, drifting-signature regimes a real machine presents; the value demonstrated
   here is the dropout-routing machinery and the detection result (learned AUC 0.980).
3. **NV neutron tolerance (SH-037).** The 39x degradation retention of criterion C5 is an acceptance target whose
   confirming irradiation-plus-charge-state study is the follow-on that closes it.

## Firewall (public-safe by construction)
This package is the **public reconstruction evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is the machine this reconstruction stack serves, with a fuel mission and no
   net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine. The breeder centrepost and the burner
   plug coil are held distinct throughout; no reconstruction result borrows a plug-coil number. No supply-chain,
   blueprint, or roadmap content beyond the public canon timeline appears; economics, siting and service-level content
   are reported separately and are not part of this deposit. The product lines are named by function throughout.

`scripts/KFE-078_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the reconstruction accuracy, the precursor ROC, the radiation-retention curve, the lead-time, NV-sensor
  and uncertainty decks are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the AI and quantum-control foundation, the equilibrium
  and stability case, the quench-detection and NV-sensing study, the certified safety filter, the maturity-gated
  authority principle, the neural-operator flux surrogates, the calibrated-uncertainty and out-of-distribution layers,
  and the diagnostic-suite state estimator; a human-readable `KFE-078_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).

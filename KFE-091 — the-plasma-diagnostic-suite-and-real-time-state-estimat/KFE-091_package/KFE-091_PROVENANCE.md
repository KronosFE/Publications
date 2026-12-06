# Provenance & validation, KFE-091

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point
(I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, triangularity -0.30, centrepost peak field 16.84 T), the
frozen configuration of the companion free-boundary equilibrium and ideal-MHD stability case (beta_p 0.371, q95 2.90,
internal inductance 1.40, reconstructed triangularity -0.334, beta_N 2.13; BR-L1-A12). The estimation anchors are the
graph-neural-network reconstructor (learned AUC 0.980, reconstruction NRMSE 0.396 against linear baselines 0.384 and
0.354; KX-L1-A12), the multi-modal fusion detector (AUC 0.992 against 0.976 magnetization and 0.921 strain, TPR 0.857 at
1 percent FPR and 0.597 at 0.1 percent; KX-L1-A20), the precursor lead time (47.2 ms vs 2.6 ms for the raw magnetization
signal, an about 18x margin; KX-L1-A20), the observability result (mean R-squared about 0.86 from six diagnostics;
AG-CX-30), the in-winding NV channel (0.189 pT Hz^-1/2, 125 kHz, 28.03 GHz/T, quench step 100 mT at per-shot SNR of
order 10^9; KX-L1-A22), the neutron-camera forward-model balance (leakage 0.121, net TBR 1.026, heating 74.6 MW,
1.2e8 histories; BR-L1-A5), the bolometry cooling anchors (tungsten 5.7e-32, argon 1.45e-33 W m^3 at 15 keV, brems near
15 percent; BR-L2-A29), and the confinement anchor (tau_E 0.358 s, H98 1.0; BR-L1-A4).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the suite:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary reference | FreeGS-family free-boundary Grad-Shafranov solver | magnetics inversion reference on the 129x129 grid; the self-consistent equilibrium the estimator holds |
| Neutron-camera forward model | OpenMC with a continuous-energy ENDF/B-VIII.0 library | the 14 MeV source the collimated camera unfolds against (1.2e8 histories) |
| Bolometry emissivity | collisional-radiative solver (radas / ColRadPy) | the impurity cooling functions the bolometry chain is calibrated against |
| Real-time state estimator | PyTorch message-passing graph network | amortised posterior-mean estimator over the sensor graph; state reconstruction and the joint precursor logit |
| Fused detector | NumPy/SciPy matched filter | the quadrature-fused strain-rate / magnetization precursor and its ROC/AUC analysis |
| Observability | scikit-learn ridge surrogate | the Fisher-information spectrum and the minimal-set coefficient of determination |
| Temporal fusion | extended / unscented / ensemble Kalman recursion | fuses the estimate across time; the shadow state that leads the plant |
| In-winding quantum channel | analytic NV shot-noise model (NumPy/SciPy) | sensitivity, bandwidth, quench-step SNR |

The broader reference ecosystem (CGYRO and GENE for gyrokinetic transport, NIMROD for extended MHD, OpenMC with DAGMC for
CAD-faithful neutronics) supplies the high-fidelity training data and the independent cross-checks. The heavy training and
sweep solves ran on a GPU high-performance-computing campaign. No hardware model or vendor is named, and no economic
quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / constructed**: the criterion holds on the frozen, twin-synthetic solves (the graph reconstruction and
  precursor-detection metrics, the observability result, the NV per-shot SNR), or is constructed on a demonstrated
  machinery (the epistemic gate and the recursive/temporal filter, built on the posterior-covariance estimator).
- **Acceptance-gated target**: the named retirement test has not yet measured the criterion on hardware (the NV
  neutron-tolerance retention to 39x, SH-037, and the five physical-inversion analyzers SH-107 to SH-110 and BR-71).

The detection study uses 2e4 trials per class in a deliberately weak-signal regime, with the per-sample separation set
well below the design-basis fault so that the ROC is not scored in the saturated corner where every detector reaches
unity. The reconstructed ROC follows the binormal model and reproduces the frozen operating points to within 0.01.

## The honest gate
1. **NV neutron tolerance (SH-037).** The in-winding NV sensor's neutron tolerance is the open item: the analytic
   sensitivity assumes an ensemble dephasing time and readout contrast that degrade under the high background field,
   cryogenic operation and neutron irradiation of the diamond. The registered model-fusion backup retains fused precursor
   AUC at or above 0.95 with the NV channel degraded by up to 39x; the confirming irradiation-plus-charge-state study is
   the follow-on that closes the item.
2. **The reconstruction result, stated plainly.** On a jointly-Gaussian synthetic field the graph estimator NRMSE 0.396
   matches but does not beat linear interpolation (0.384) and the ridge / linear-MMSE floor (0.354), because for a
   jointly-Gaussian field linear-MMSE is provably optimal. The graph estimator's advantage is reserved for the
   non-Gaussian, drifting-signature regimes a real machine presents; the value demonstrated here is the dropout-routing
   machinery and the detection result (learned AUC 0.980).
3. **Twin-synthetic fidelity and the staged analyzers.** All learned metrics are at twin-synthetic fidelity; the
   confirming measurement is a hardware-in-the-loop diagnostic bench. The physical-inversion analyzers for the classical
   diagnostics (Thomson SH-108, interferometer SH-109, bolometer SH-107, magnetic-probe drift SH-110, neutron-camera
   unfolding BR-71) are pre-registered acceptance targets built to the demonstrated pattern.

## Firewall (public-safe by construction)
This package is the **public estimation evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is the machine this suite instruments, with a fuel mission and no
   net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine. The breeder centrepost and the burner
   plug coil are held distinct throughout; no estimation result borrows a plug-coil number. No supply-chain, blueprint, or
   roadmap content beyond the public canon timeline appears; economics, siting and service-level content are reported
   separately and are not part of this deposit. The product lines are named by function throughout.

`scripts/KFE-091_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the estimator performance and ROC, the observability curve, the dropout-robustness curve, and the
  NV-sensor deck are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the AI and quantum-control foundation, the equilibrium
  and stability case, the neutronics and collisional-radiative twins, the certified safety filter, the virtual-sensor
  mesh, the coupled digital twins, and the calibrated-uncertainty and out-of-distribution layers; a human-readable
  `KFE-091_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative author of the deposit record (P. I. Ford).

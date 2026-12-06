# Provenance & validation, KFE-026

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its register serial attached. The record does not re-derive physics; it holds each anchor exactly and records the
code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the fused area under the ROC 0.992, the true-positive rate 0.857 at 1% false alarm, the NV
sensitivity 0.189 pT/sqrt(Hz), the MIITs lead 47.2 ms against 2.6 ms, and the two-magnet margins 49.5 K and 37.1 K).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the magnet-protection study:

| Domain | Code | Role |
|--------|------|------|
| Detection synthesis | vectorised detection Monte-Carlo + matched filter (KRONOS_TOOLKIT) | 2e4-trial-per-class weak-fault ROC synthesis (KX-L1-A20) |
| Sensor model | double-precision NV sensor model | shot-noise sensitivity and dual-mode readout (KX-L1-A22) |
| Magnet margin | coil critical-surface load line | two-magnet temperature-margin map on each magnet's own surface (KX-L1-A15) |
| State estimation | graph-neural-network reconstructor | model-fusion backup channel (KX-L1-A12) |
| Neutronics | OpenMC / DAGMC Monte-Carlo neutron transport | in-winding fast-fluence and displacement-damage rate |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The detection metrics follow the matched-filter statistic and the equal-weight quadrature fusion
z_F = (z_S + z_M)/sqrt(2); because the fused statistic is Gaussian with a shifted mean, its receiver-operating
characteristic is closed form (TPR(a) = Phi(mu_z - Phi^{-1}(1-a)), AUC = Phi(mu_z / sqrt(2))). Substituting the
frozen window means 2.00 (strain), 2.78 (magnetization) and 3.38 (fused) reproduces AUC {0.921, 0.976, 0.992} and
TPR at 1% false alarm {0.372, 0.671, 0.857}; the Monte-Carlo synthesis is deterministic under a fixed campaign seed
and agrees with the closed form within the Monte-Carlo standard error. The NV sensor metrics are the analytical
evaluation of the shot-noise sensitivity and the dual-mode readout at the conservative in-winding parameter set,
carried in double precision. The computationally dominant detection synthesis and the reconstructor ran on a GPU
high-performance-computing campaign; the sensor-model and load-line evaluations were cross-checked on an in-house
verification node, so that no reduced result enters the design record without a reference check. No hardware model
or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen synthetic study (detection) or the analytical sensor model,
  with any method condition stated plainly (for example the detection metrics computed in a weak-fault regime with
  per-sample signal-to-noise ratios set 10 to 30 times below the design-basis fault, a condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The one open item is carried as an
honest, binding statement: the in-winding NV sensor's neutron tolerance is the open engineering question, bounded
here by the model-fusion backup that retains precursor AUC >= 0.95 at up to 39x NV degradation (KFE-CF-SH-037); a
dedicated NV neutron-tolerance study, irradiation together with first-principles charge-state modelling, is the
follow-on, and the hardware-in-the-loop coil-prototype bench is the gate to a magnet-qualified protection system.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, domain, title, and verdict are published. Compute
   descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor
   named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit.

`scripts/KFE-026_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the detector characteristic, the NV sensor scaling, the neutron-degradation
  retention and the two-magnet margin are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the REBCO magnet basis, the register, the platform, the AI and
  quantum paper, and the breeder; a human-readable `KFE-026_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.

# Provenance & validation, KFE-087

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics or re-train a model; it holds each anchor exactly and records the
code that produced it and the conditions that make it hold. Two anchor sets are grounded and non-synthetic: the published
source-machine parameters and the frozen nine-device extrapolation ledger (register anchor KX-L1-A7), whose
experiment-to-IPB98(y,2) confinement ratio is 0.93 to 1.46 (mean 1.19, standard deviation 0.21) and whose breeder reach is
1.48x in field, 3.9x in current and 2.0x in density. The transfer, ROC, coverage and fleet figures are a deterministic,
reproducible synthetic study (seed 20260726) that demonstrates the transfer mechanism end-to-end.

## How the evidence was produced
Each result names the code that produced it. The public code stack for the transfer bridge and its basis:

| Domain | Code | Role |
|--------|------|------|
| Transfer bridge | PyTorch (data-parallel) | pre-training with maximum-mean-discrepancy, CORAL and importance-weighting alignment penalties; warm-start fine-tuning with an elastic anchor; the gated-promotion transition system and signed lineage (KFE-CF-SH-178, KFE-CF-SH-050; data augmentation KFE-CF-SH-177) |
| Honest uncertainty | split-conformal calibration under covariate shift (NumPy/SciPy) | the likelihood-ratio-weighted calibration that restores distribution-free coverage on the shifted target |
| Extrapolation ledger | KRONOS toolkit with the IPB98(y,2) scaling | the nine-device post-diction and the breeder reach factors, verified by the method of manufactured solutions and a grid-convergence index (KX-L1-A7) |
| Physics grounding | CGYRO, free-boundary equilibrium reconstruction, OpenMC | the reference-code stack that grounds the synthetic diagnostic feature set and the neutronics context of the breeder's protection |
| Drift and cross-check | distribution-shift and out-of-envelope monitors | the rollback trigger and the second, out-of-band verification path (KFE-CF-SH-040, KFE-CF-SH-075, KFE-CF-SH-144) |

The disruption pre-training and fine-tuning run as data-parallel training on a GPU high-performance-computing campaign; the
frozen-anchor evaluation and the deterministic mechanism study run on an in-house node, so any reader can regenerate every
figure from the deposited script without a GPU allocation. No hardware model or vendor is named, and no compute-cost figure
is reported.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Reproduced / in place**: a register-grounded value re-run from frozen inputs and matched (the ledger KX-L1-A7, the
  source-machine parameters), or a governance guarantee that is defined and enforced now (the gate that blocks a
  non-conforming model, the rollback on injected drift, and the complete end-to-end lineage of KFE-CF-SH-178).
- **Demonstrated (synthetic)**: a frozen result of the deterministic seed-20260726 study that isolates the transfer
  mechanism (the transfer gain, the operating curve, the restored coverage, the authority cap).

One honest limitation is carried as an open, bounded statement: the quantitative transfer gain over a from-scratch model is
a pre-registered acceptance target demonstrated on a deterministic synthetic study, not a settled result on the breeder's
own data, because the breeder has not yet run. The study demonstrates that alignment reduces the divergence term, that
fine-tuning adapts it, and that conformal recalibration keeps coverage; the on-machine gain firms up only as the
public-tokamak corpus and the breeder's early operating data accrue. The federated fleet layer is the easier, later
(NOAK-horizon) mirror, contingent on the fleet existing. Neither bears on the governance guarantees, which are in place now.

## Firewall (public-safe by construction)
This package is the **public engineering evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept qualitative
   ("a GPU high-performance-computing campaign"), with no hardware model or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content beyond
   the public canon appears; economics is reported separately and is not part of this deposit. The on-axis field (8.0 T)
   and the peak centrepost field (16.84 T) are kept as the two distinct magnet systems they are, and the breeder centrepost
   and the burner plug coil (26.49 T) are never conflated. Public-tokamak data belong to their originating facilities.

`scripts/KFE-087_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived and no model is re-trained.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results scorecard,
  dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the transfer curve, the operating curve, the coverage calibration, the extrapolation
  ledger and the federated-fleet curve are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder, the disruptions and negative-triangularity
  companions, the AI and quantum-control foundation, and the out-of-distribution, calibrated-uncertainty, maturity-gated
  authority and MLOps layers; a human-readable `KFE-087_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).

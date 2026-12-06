# Provenance & validation, KFE-104

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its gate serial
attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced it and the
conditions that make it hold. The methodology itself is the contribution: each headline quantity is a provenance tuple carrying its
frozen value, an evidence tag ([D] derived, [T] declared, [R] retrieved, [Q] open), a named content-hashed regenerating script, the
host, the deterministic seed 20260726, an acceptance tolerance, and the reference nuclear-data library.

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the verification study:

| Domain | Code | Role |
|--------|------|------|
| 3-D neutron transport and net TBR | OpenMC + DAGMC | continuous-energy Monte Carlo on ENDF/B-VIII.0 (local) against the original cloud FENDL-3.2 evaluation; the two independent nuclear-data libraries of the cross-library test (BR-L2-A7) |
| Nonlinear / linear gyrokinetics | CGYRO | reg01 linear case byte-identical to the bundled reference (omega -0.2384, gamma +0.3179); BR-L2-A17 |
| Quasilinear transport and profiles | TGLF / TGYRO | GA treg01 template reproduced byte-tight (out.tgyro.prec); BR-L2-A17 |
| Neoclassical transport and bootstrap | NEO | Sauter analytic cross-check |
| Free-boundary equilibrium and ideal MHD | FreeGS / FreeGSNKE (+ DCON / GPEC) | the Grad-Shafranov operator verified by manufactured solutions at observed order 2.02 (KX-L1-A6); companion KFE-014 |
| Scrape-off-layer and detachment | SOLPS-ITER | one open [Q] gate: complete input deck, solve blocked on grid-topology construction |
| Nonlinear MHD and disruption dynamics | NIMROD | nimeq equilibrium verified |
| DFT and alloy chemistry | Quantum ESPRESSO (+ MLIP) | lattice and formation-energy benchmarks |
| Anchor regression and MMS / GCI | KRONOS_TOOLKIT (KODEX) | 19 of 19 anchors byte-for-byte within tolerance; observed order 2.02 (KX-L1-A6, KX-L1-A10) |
| Learned-surrogate gates | model registry + conformal / OOD / Simplex | fused quench precursor AUC 0.992 (47 ms warning) and graph-network reconstruction AUC 0.980, admitted only behind the surrogate predicate (KX-L1-A20, KX-L1-A12) |

Reproducibility is enforced mechanically: every stochastic step uses the fixed seed 20260726, every regenerating script is
content-hashed, and every [D]-tagged anchor records its host and library. The byte-for-byte protocol compares the deterministic
output artefact against the solver's bundled regression reference and requires bit-identity (Tier 1); the independent-library
protocol re-runs the neutronics on ENDF/B-VIII.0 locally, on hardware distinct from the original FENDL-3.2 cloud evaluation, and
applies the cross-library agreement statement (Tier 2). The first-principles work ran on a GPU high-performance-computing campaign;
the deterministic reduced-order engine and the verification harnesses ran on an in-house node, so the fast loops never contend with
the first-principles fleet. No hardware model or vendor is named, and no compute-cost figure is reported.

## Validation standard
Reproduction is graded by the two-tier predicate, never conflated:
- **Tier 1 (byte-identical).** Deterministic solver output must reproduce the bytes exactly against the bundled reference.
- **Tier 2 (within tolerance).** Stochastic output (Monte-Carlo transport) must land within a stated relative tolerance, the
  relevant scale being the statistical error itself.

The campaign is accepted only when the product of all per-anchor pass indicators is unity, so "validated" is a measured pass rate
against a fixed target rather than a rhetorical claim. Two honest items are carried openly. First: the SOLPS-ITER scrape-off-layer
detachment gate has a complete input deck but its solve is blocked on grid-topology construction, so no detachment number is
asserted; it is named with an open [Q] tag and held at a lower predictive-capability-maturity rung rather than filled. Second, and
deeper: reproducibility is not validation. In the ASME V&V-20-style decomposition the parametric band about the frozen anchor is of
order ten percent on the gain, but the model-form band, absent from the validation-uncertainty budget by construction, is far
larger: the confinement-scaling choice alone spans Q from near 0.64 (an L-mode closure) to ignition-class, and the synchrotron-loss
closure in the burner power balance differs by roughly a factor of two between two standard models (the register conservatively
adopts the larger loss). Byte-for-byte reproduction cannot retire the model-form band; only an operating machine can.

## Firewall (public-safe by construction)
This package is the **public verification evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped. Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware
   model or vendor named and no cost or budget figure anywhere.
2. **Scope-level.** No net-electricity claim is made for the breeder, which is a strategic neutron source; no supply-chain,
   blueprint, or roadmap content beyond the public canon appears; economics is reported separately and is not part of this deposit.
   The breeder centrepost (16.84 T) and the burner plug (26.49 T) are kept as the two distinct magnet systems they are and are never
   conflated.

`scripts/KFE-104_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results scorecard,
  dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the cross-library TBR values, the manufactured-solution convergence, the verdict distribution
  and the solver-provenance catalog are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the de-risking register, the code-by-code backbone, the global-sensitivity and
  Bayesian optimal-experimental-design companions, the two-code cross-validation, the negative-triangularity transport basis, and the
  ideal-MHD equilibrium gate; a human-readable `KFE-104_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon verifier.

# Provenance & validation, KFE-106

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its gate serial attached. The
record does not re-derive physics; it holds each anchor exactly and records the code that produced it and the conditions that make it hold. Full
precision is not claimed beyond the public canon (for example the CGYRO linear growth rate +0.3179 and real frequency -0.2384, the net
tritium-breeding ratio 1.026 and the CAD-faithful 1.014 +/- 0.004, the two-code formation-energy agreement of 0.002 eV/atom, and the 19-of-19
verification-and-validation pass).

## How the evidence was produced
Each gate names the code that produced it. The public reference stack for the anchor-carrying domains, each solver assigned a role, a pinned
version, and a reference benchmark it must reproduce:

| Domain | Code | Role | Reference benchmark |
|--------|------|------|---------------------|
| Core turbulence | CGYRO (GACODE) | reference (gyrokinetics) | shipped case `reg01`, growth rate +0.3179 reproduced byte-identically (BR-L2-A18b) |
| Neutron transport | OpenMC + ENDF/B-VIII.0 | reference (Monte-Carlo transport) | analog 3-D balance, net TBR 1.026 (BR-L1-A5) |
| CAD geometry | DAGMC / paramak | reference (CAD-faithful chain) | (n,Xt) = 1.014 +/- 0.004 vs the frozen recipe (BR-L2-A22) |
| Equilibrium | FreeGS | reference (free-boundary Grad-Shafranov) | analytic Solovev; I_p 9.66 MA, beta_N 2.13, q95 2.90 (BR-L1-A12) |
| Materials | Quantum ESPRESSO | reference (plane-wave DFT) | second independent DFT solver, formation energy to 0.002 eV/atom (BR-L2-A9) |
| Design point | KRONOS_TOOLKIT (KODEX) | surrogate (0-D/1-D reduced-order) | 19/19 frozen anchors reproduced to the digits carried (KX-L1-A10) |
| Verification | KRONOS_TOOLKIT `verify` | gate (MMS/GCI/Sobol/PCMM) | 19/19 frozen anchors PASS (KX-L1-A6) |

The extended open-source toolchain closes its own gates on the same platform and under the same ledger: FESTIM returns a steady tritium permeation
of 5.2e14 T m^-2 s^-1 (about 0.6% of the incident flux, tungsten-diffusion-limited, BR-L2-A25), and RustBCA sweeps the 36-case D/T/He erosion
matrix and finds sub-monolayer physical sputtering per pulse at the design-point flux (BR-L2-A27). Counting the marquee references together with
this toolchain, roughly twenty established community codes span every physics family, so no family rests on a bespoke in-house solver.

The verification mathematics is applied uniformly: an exact decomposition of total predictive error into surrogate, discretization and model-form
terms; Richardson extrapolation and the grid-convergence index (safety factor F_s = 1.25) for solution verification; the method of manufactured
solutions for code verification; the Monte-Carlo standard-error law (standard error proportional to N^-1/2) for the stochastic references; the
Sobol variance decomposition for sensitivity; a Minkowski-L1 area validation metric where a distribution is available and an absolute-scale metric
for near-zero quantities such as the alloy formation energy; and a hash-chained, tamper-evident provenance ledger in which each gate record binds
the input digest, the code identity, the pinned version, the run parameters, and an output digest.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Byte-reproducible**: re-executing the gate under its recorded inputs, code, version and parameters returns the recorded output digest exactly.
  The CGYRO linear reference meets this stronger standard against its shipped case `reg01`.
- **Value-reproducible**: the recomputed quantity lies within the pre-registered tolerance of the recorded one. The reduced-order engine and the
  formal V&V suite meet this standard across all 19 anchors; the CAD-faithful neutronics chain and the two-code DFT agreement are cross-code
  instances of it.

A number is admitted to the frozen register only through the promotion rule: it reproduces its reference within tolerance, attains its nominal
conformal coverage on held-out data, sits inside the validated distribution, and clears the maturity floor. One honest gate is carried openly: the
forward neural-operator surrogate layer is validated code by code on a staged schedule and is not yet fully closed; its gates are carried in the
ledger as planned features rather than executed runs, and no learned surrogate presently supplies a frozen anchor. The conformal and
out-of-distribution instruments rest on an exchangeability assumption between calibration and deployment; sustained plant drift is monitored and
triggers recalibration, and a standing independent-replication and adversarial red-team program sits above self-verification.

## Firewall (public-safe by construction)
This package is the **public computational-credibility evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and financials are dropped.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost figure reported. The ledger is purely technical; no cost information is attached to any run.
2. **Scope-level.** No net-electricity claim is made for the breeder, which is framed function-first as a neutron source with a tritium-breeding
   mission; no supply-chain, blueprint, or roadmap content beyond the public canon timeline appears; economics is reported separately and is not
   part of this deposit. The breeder centrepost field (16.84 T) and the burner end-plug field (26.49 T) are kept as the two physically distinct
   magnet systems they are and are never conflated.

`scripts/KFE-106_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results scorecard, dark/light, print-clean,
  table of contents, page-per-section PDF.
- **Live data:** the 47-solver catalog, the role/version/reference-benchmark provenance table, the worked cross-checks, the Monte-Carlo convergence
  and the cross-code agreement are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the verification-first provenance companion, the two-code cross-validation, the register, the
  CAD-faithful neutronics, the nuclear-data UQ, the global UQ, the maturity-gated authority, the digital twins, and the negative-triangularity
  confinement record; a human-readable `KFE-106_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon verifier.

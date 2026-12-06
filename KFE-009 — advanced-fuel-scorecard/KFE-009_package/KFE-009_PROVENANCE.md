# Provenance & validation, KFE-009

## Source of the numbers
Every Kronos operating value in this record is a **frozen public-canon anchor**, carried verbatim from the
Kronos public freeze. The competitive fuel grades are **public reaction physics**, computed from published
parametrizations and evaluated nuclear data, not asserted. The record does not re-derive the frozen anchors;
it holds each exactly and records the code that produced it. Full precision is not claimed beyond the public
canon rounding (for example f_n = 5.44 %, Q_E = 1.318).

## How the evidence was produced
Each scorecard axis names the code that produced it. The public code stack:

| Domain | Code | Role |
|--------|------|------|
| Reactivity / power balance / operating point | KRONOS_TOOLKIT (KODEX) | Bosch–Hale & Nevins–Swain kernels, four-branch D–³He power balance, damped-Newton root-finder |
| Reactivity benchmark cross-check | Gauss–Laguerre quadrature | direct quadrature of the S-factor cross-sections |
| Neutron source spectrum | OpenMC + DAGMC | Monte-Carlo transport, CAD-faithful geometry |
| Activation / inventory | FISPACT-II class | transmutation cross-check of the neutron budgets |
| Evaluated nuclear data | ENDF/B-VIII.0 · NACRE-II | cross-sections and covariance envelopes |

The reactivity and power-balance kernels carry a frozen-anchor regression suite that must reproduce the
breeder and burner design points before any sweep is accepted. The fuel-mix scan and the Latin-hypercube
nuclear-data uncertainty ensemble, embarrassingly parallel across the design grid, ran on a GPU
high-performance-computing campaign; the reduced-order solves run on commodity CPU.

## The reconstruction that anchors the paper
The burner's 5.44 % neutron fraction is reconstructed from the frozen four-branch power balance
(P_fus = 4298.5 MW): the neutron-free primary D–³He channel carries 3868.0 MW; the two D–D branches 129.7 and
124.8 MW; the catalyzed D–T 176.0 MW. Applying the exact two-body branching ratios φ_DDn = 0.749 and
φ_DT = 0.800 gives P_n = 234.3 MW and f_n = 5.45 %, reproducing the register anchor of 233.95 MW and 5.44 %
to within 0.01 %. The neutron budget is therefore fully accounted for by the deuterium content of the fuel,
not by the primary reaction, which makes no neutron.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced physics, with any
  requirement-class input stated plainly.
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The one honest cost on the
ruler, D–³He fuel availability, is carried as a real finding: burner-fleet-scale helium-3 is lunar-gated, and
this record quantifies that rather than resolving it.

## Firewall (public-safe by construction)
This package is the **public reaction-physics-and-architecture evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment detail, intellectual-property framing,
   and financials are dropped. The computational-methodology section is held to the public code stack with no
   vendor or accelerator model names.
2. **Scope-level.** No supply, blueprint, or roadmap content beyond the public canon timeline appears;
   economics is reported separately and is not part of this deposit.

`scripts/KFE-009_verify_canon.py` asserts the public canon is present and the competing-interests line is
exact. The full internal firewall sweep, with the complete leak-pattern enumeration, runs at build time and
is not part of this public package.

## Changelog v1 → v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the reactivity ladder, the neutron-fraction scorecard, the four-branch power balance, and the
  fuel-mix scan are shipped as CSV and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder, the two burners, the
  direct-conversion paper, and the integrated platform, and to the KODEX code family; a human-readable
  `KFE-009_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.

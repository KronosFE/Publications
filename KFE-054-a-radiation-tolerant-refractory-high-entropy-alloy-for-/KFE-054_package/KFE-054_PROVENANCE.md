# Provenance & validation, KFE-054

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the flagship formation energy +0.003 eV/atom, the entropy-stabilization ratio Omega about 111 at Tm 2,777 K, the
helium swelling 0.024% in tungsten and 0.017% in Fe-9Cr at 226 appm He/fpy, the 52.7 against 108.8 displacements per
15 keV cascade, and the Pugh B/G band [1.83, 2.22]).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the radiation-tolerant refractory HEA:

| Domain | Code | Role |
|--------|------|------|
| Composition screen | CHGNet universal MLIP (via pymatgen) | pre-ranks the combinatorial refractory space by cohesive energetics at negligible cost per composition; 3,162 screened, 2,853 pass the mechanical-admissibility and Hume-Rothery gates as BCC-stable candidates |
| Formation energy | Quantum ESPRESSO (pw.x) | plane-wave DFT, PBE pseudopotentials, variable-cell relaxation on special quasi-random structures; the flagship W-Ta-V-Ti converges to +0.003 eV/atom |
| Cross-check (DFT) | second independent plane-wave DFT solver | code-to-code cross-validation of the central formation energy; the two solvers (+0.0147 and +0.016 eV/atom) agree to 0.002 eV/atom |
| SQS generation | mcsqs (Monte-Carlo objective) | special quasi-random structures whose pair and multisite correlation functions match the ideal random alloy |
| Displacement damage | SPECTRA-PKA primary-knock-on spectra driven into LAMMPS cascades | NRT and arc-dpa displacement production with automated Wigner-Seitz defect counting; 52.7 (W) against 108.8 (Fe) per 15 keV cascade |
| Helium swelling | reduced van-der-Waals bubble model + fleet kinetic-Monte-Carlo | reaction-rate swelling at the bubble population (0.63 nm, 2.3e23 /m3); 0.024% (W) and 0.017% (Fe-9Cr) at 226 appm He/fpy |
| Elastic screen | reduced-order elasticity | Born stability and Pugh B/G in [1.83, 2.22] for every screened composition |
| Activation | OpenMC depletion with ALARA/FISPACT-class inventory | clean-palette waste class on the 85.04 MW-normalized source; clearable at 100 yr with a long-lived fraction of zero |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point and stability-descriptor anchor set |

The heavy electronic-structure and cascade solves ran on a GPU high-performance-computing campaign; the reduced-order
radiation, elasticity and analytic layers were cross-checked on an in-house verification node, so that no reduced result
enters the design record without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the finite-temperature free-energy basis of the single-phase claim, the reduced-order
  elastic screen standing in for the full elastic tensor, the single-temperature nature of some radiation inputs).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The flagship formation energy is established by the two-code DFT agreement and the independent verification-and-validation
pass; the microstructural stability by the Hume-Rothery descriptors and the entropy-stabilization ratio; the radiation
tolerance by the reaction-rate and kinetic-Monte-Carlo agreement on a nano-bubble, sub-one-percent-swelling picture and
the cascade displacement counts; and the activation by the full-chain depletion. The dense-mesh DFT refinement, the full
elastic tensor, and the experimental coupons are carried as open items (see the honest gate).

## The honest gate
1. **A computationally grounded design, not a qualified material.** The formation energies are near-neutral,
   marginally positive for the tantalum-bearing members, so thermodynamic stability rests on the finite-temperature
   entropy term rather than on a strongly negative enthalpy; the single-phase claim is a free-energy argument that a
   dense-mesh DFT refinement is confirming to the final digit, and the full DFT elastic tensor C_ij that would replace
   the reduced-order Pugh screen is deferred to a dedicated calculation. The confirming measurement is experimental:
   synthesized coupons with XRD single-phase verification and post-irradiation examination of swelling and mechanical
   properties, along the two processing routes. Until those coupons exist the alloy is a computationally grounded
   design; the value of the present work is that it makes the target composition, its stability physics, and its
   manufacturing route explicit enough to test.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information.
2. **Scope-level.** No net-electricity claim is made for the breeder or the burner; no supply-chain, blueprint, or
   roadmap content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit. The plasma-facing roles are named by function (breeder first wall and divertor, burner direct-energy-converter
   electrode), which are distinct machines.

`scripts/KFE-054_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the formation-energy family, the entropy-stabilization ladder, and the
  helium-swelling result are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the low-activation alloy
  family, the tantalum-free family, the discovery pipeline, the first-wall damage study, and the activation study; a
  human-readable `KFE-054_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative single author of the deposit record (P. I. Ford).

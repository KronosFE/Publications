# Provenance & validation, KFE-053

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding
(for example the near-neutral formation energies equiatomic HEA +0.003, first wall +0.007, divertor +0.015, blanket
+0.021, Ta-free -0.002 to -0.015 eV/atom; the mixing free energy -0.11 to -0.12 eV/atom at 1000 K; the
valence-electron concentrations 4.88 to 5.31; and the activation clearance ladder intermediate-level at one year,
low-level at ten years, clearable at one hundred years).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the low-activation refractory-alloy screen:

| Domain | Code | Role |
|--------|------|------|
| Composition screen | CHGNet (via pymatgen) | pretrained universal graph neural-network interatomic potential; relaxes each candidate cell and ranks a 7500-composition space against CHGNet-relaxed elemental references; a hull-versus-elements proxy used for ranking only, over-binding by 0.1 to 0.3 eV/atom relative to DFT |
| Disordered-alloy cell | special-quasirandom-structure generator | 16-atom BCC 2x2x2 cells matching the random pair- and triplet-correlation functions; frozen seed 20260726 for exact reproducibility |
| Confirmation | Quantum ESPRESSO (pw.x), PBE | plane-wave pseudopotential density-functional theory; variable-cell BFGS relaxation to the force and stress ground state; spin polarization where a magnetic element (Cr, Fe) is present; the near-neutral formation energies |
| Cross-check (DFT) | a second independent plane-wave solver | reproduces the divertor lead at +0.016 eV/atom against the Quantum ESPRESSO +0.0147; the consolidated anchor is +0.015 eV/atom |
| Activation filter | OpenMC + a FISPACT-II class inventory solver | Monte-Carlo neutron transport supplies the flux-weighted spectrum; the transmutation-decay (Bateman) network sets the decay-heat and waste-class evolution; excludes compositions with a long-lived tail |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The formation energies are computed on a coarse 16-atom SQS cell; the divertor lead relaxation converged in twelve
ionic and cell steps to a final total energy of -8118.06554 Ry from an ideal-Vegard SQS start of -8118.04145 Ry (a
relaxation energy of -0.0205 eV/atom), giving +0.0156 eV/atom against the BCC elemental references, independently
reproduced at +0.016 eV/atom. The BCC-W reference smoke test returns -12.7625 eV/atom on every node, matching the
tracker unblock value; the spin-polarized BCC-Cr elemental reference is fixed at -248.219 Ry per cell; and all SQS
decorations use the frozen seed 20260726. The first-principles transport and screening workload ran on a GPU
high-performance-computing campaign; the reduced-order and analytic layers were cross-checked on an in-house
verification node, so that no reduced result enters the design record without a reference-code check. No hardware
model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced first-principles solves, with any
  method condition stated plainly (for example the coarse SQS cell, the elemental-reference convention of the
  formation energy, the single service temperature of the mixing free energy).
- **Closed-demonstrated**: the named retirement test has measured the criterion on fabricated material.

The near-neutral ordering is established by the DFT confirmation and its two-code agreement on the divertor lead; the
entropy stabilization follows from the ideal configurational mixing entropy; the single-BCC consistency follows from
the valence-electron concentration. The dense-cell confirmation and the mechanical, ductility and irradiation
qualification are carried as open items (see the honest gates). The two open items are stated as honest, binding
statements rather than solved numbers.

## The honest gates
1. **Coarse-cell formation energy.** The formation energies are a 0 K thermodynamic screen on a coarse 16-atom SQS
   cell. A dense 8x8x8 refinement is required to confirm the near-neutral ordering to the last digit and is carried
   openly as a second wave, not completed here.
2. **Not a proof of single-phase stability or of performance.** Formation energy against the elemental references
   does not by itself establish single-phase stability against all competing ordered compounds (the references are the
   elements, not a full convex hull with binaries), nor does it establish the mechanical properties, ductility, or
   irradiation tolerance of the leads, which are separate qualification studies. No composition is presented as a
   validated stable phase.

Near-neutrality is read correctly as the expected thermodynamic signature of a genuine high-entropy solid solution:
a deeply negative formation energy would signal an ordering tendency and a competing intermetallic, the precipitation
the design must avoid. The defensible claim is the entropy-stabilized design-and-processing route that realizes and
retains these low-activation compositions as a usable single-BCC microstructure, not an intrinsic 0 K
enthalpy-stability claim the formation energies do not support.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute
   descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor
   named and no compute-cost information.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder and burner product lines are named by function and the materials are common to both.

`scripts/KFE-053_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the near-neutral family, the enthalpy-entropy decomposition, and the activation
  clearance ladder are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the radiation-tolerant
  processing route, the tantalum- and rhenium-free family, the discovery pipeline, the quantum-chemistry companion,
  and the lifetime, activation and plasma-material-interaction studies; a human-readable `KFE-053_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Title:** the public v2 title reads "... Formation-Energy Screening and Entropy-Stabilized Alloy Design"; the
  v1 patent-claim phrasing is not used in the public record.

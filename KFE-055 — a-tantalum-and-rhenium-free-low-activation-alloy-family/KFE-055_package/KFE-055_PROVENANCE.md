# Provenance & validation, KFE-055

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding
(for example the three family formation energies -0.002 eV/atom for the divertor and first-wall members and -0.015 for
the DEC electrode; the Ta-bearing analogues +0.015 and +0.007; the no-penalty margins -0.017 and -0.009 eV/atom; the
configurational entropies 1.321, 1.228 and 1.143 R and the entropy term -0.08 to -0.11 eV/atom at 800 to 1000 K).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the tantalum- and rhenium-free alloy family:

| Domain | Code | Role |
|--------|------|------|
| Pre-screen | CHGNet (via pymatgen) | pretrained universal graph neural-network interatomic potential; ranks candidate refractory compositions by predicted stability before the DFT confirmation (roster BR-L2-A8); a surrogate used for ranking only |
| Disordered-alloy cell | special-quasirandom-structure generator | 16-atom BCC cells matching the random pair- and triplet-correlation functions of the four-element solid solution; frozen seed 20260726 for exact reproducibility |
| Confirmation | Quantum ESPRESSO 7.3.1 (GPU build, pw.x), PBE | plane-wave PAW density-functional theory; spin-polarised (nspin=2, Cr initial magnetization 0.4) variable-cell relaxation to the force and stress ground state; 60 Ry wavefunction and 600 Ry charge-density cutoffs; Marzari-Vanderbilt cold smearing 0.02 Ry; SCF converged to 1e-6 Ry; 4x4x4 alloy mesh, 12x12x12 elemental mesh; the family formation energies |
| Cross-check (DFT) | a second independent plane-wave solver | reproduces the Ta-bearing divertor analogue at +0.016 eV/atom against +0.0147; the consolidated anchor is +0.015 eV/atom (fleet cross-check BR-L2-A9) |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

Every number in this paper is computed at one level of theory, so the three alloys are directly comparable and the
family is internally consistent. The four BCC elemental references, at the same nspin=2 level on a 12x12x12 mesh, are
W -760.261, V -214.025, Ti -183.688 and Cr -248.219 Ry/atom; chromium is the delicate leg because its
antiferromagnetic tendency makes the reference sensitive to the spin treatment, and the value reproduces an
independent local determination (-248.218 Ry/atom) to 1e-3 Ry, anchoring the reference set and every formation energy
with it. The formation-energy arithmetic is traceable in one closed-form step: for the DEC-electrode alloy Cr2Ti5V1W8
the weighted reference sum is -7710.991 Ry and the relaxed cell energy -7711.009 Ry, a difference of -0.018 Ry over
16 atoms, which at 13.606 eV/Ry is -0.015 eV/atom, matching the tabulated value; the same step reproduces -0.002
eV/atom for the divertor and first-wall members. The BCC-W reference smoke test returns -12.7625 eV/atom on every node,
and all SQS decorations use the frozen seed 20260726. The heavy first-principles work ran as a GPU-accelerated
campaign; the reduced-order pre-screen and reference bookkeeping ran on an in-house verification node, so that no
reduced result enters the design record without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced first-principles solves, with any
  method condition stated plainly (for example the coarse 4x4x4 k-mesh, the elemental-reference convention of the
  formation energy, the single operating-temperature band of the mixing free energy).
- **Closed-demonstrated**: the named retirement test has measured the criterion on fabricated material.

The no-penalty result is established by comparing each Ta-free member against its Ta-bearing analogue at the identical
level of theory; the entropy stabilization follows from the ideal configurational mixing entropy of each composition.
The dense-mesh reconciliation and the mechanical, ductility and irradiation qualification are carried as open items
(see the honest finding). They are stated as honest, binding statements rather than solved numbers.

## The honest finding
1. **Coarse-mesh formation energy.** The tabulated formation energies are taken at the alloys' 4x4x4 k-mesh. Because
   the formation enthalpy of an entropy-stabilised HEA is only a few meV/atom, a converged 8x8x8 dense-mesh
   reconciliation of the whole family is landing to finalise each number to the meV level, not completed here. The
   physically meaningful conclusions do not depend on the last meV: the entropy term dominates the enthalpy by an order
   of magnitude, so the family stays entropy-stabilised and viable; and the Ta-free-versus-Ta-bearing ordering is a
   difference of like calculations in which the mesh error largely cancels.
2. **Not a proof of single-phase stability or of performance.** A formation energy against the elemental references
   does not by itself establish single-phase stability against all competing ordered compounds (the references are the
   elements, not a full convex hull with binaries), nor does it establish the mechanical properties, ductility, or
   irradiation tolerance of the compositions, which are separate qualification studies. No composition is presented as
   a validated stable phase.

Near-neutrality is read correctly as the expected thermodynamic signature of a genuine high-entropy solid solution:
a deeply negative formation energy would signal an ordering tendency and a competing intermetallic, the precipitation
the design must avoid. The defensible claim is the entropy-stabilized design-and-processing route that realizes and
retains these low-activation compositions as a usable single-BCC microstructure, not an intrinsic 0 K
enthalpy-stability claim the formation energies do not support.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, patent and invention framing,
   and financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute
   descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor
   named and no compute-cost information.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder and burner product lines are named by function and the low-activation alloy design language is common to
   both.

`scripts/KFE-055_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the duty-matched family and its Ta-bearing analogues, the enthalpy-entropy
  decomposition, and the activation motivation are shipped as CSV/JSON and rendered as inline figures regenerated from
  data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the near-neutral screen this
  extends, the radiation-tolerant processing route, the discovery pipeline, the quantum-chemistry companion, and the
  lifetime, activation and plasma-material-interaction studies; a human-readable `KFE-055_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Title:** the public v2 title reads "... A First-Principles Formation-Energy Study"; the v1 patent-claim phrasing
  is not used in the public record.

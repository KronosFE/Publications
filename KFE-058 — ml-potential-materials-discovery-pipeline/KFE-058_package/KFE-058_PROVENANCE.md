# Provenance & validation, KFE-058

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the screen 3,162 to 2,853, the measured surrogate offset 0.1 to 0.3 eV/atom with a blanket outlier of minus
0.41, the confirmed near-neutral band minus 0.015 to plus 0.021 eV/atom with the flagship at plus 0.003, the two-code
agreement to 0.002 eV/atom, and the clean-palette clearable endpoint at 100 years with a long-lived fraction of zero).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the discovery pipeline:

| Stage / domain | Code | Role |
|----------------|------|------|
| Stage 1, composition screen | CHGNet universal MLIP (via pymatgen) | relaxes and ranks each candidate at near-DFT accuracy and roughly three orders of magnitude lower cost per relaxation; 3,162 screened, 2,853 pass the single-phase BCC acceptance test |
| Stage 2, confirm | Quantum ESPRESSO (pw.x) | plane-wave DFT, PBE functional, variable-cell relaxation on special quasi-random structures; the divertor lead relaxes in 12 ionic steps to +0.0156 eV/atom, re-basing the strongly negative CHGNet ranking to near-neutral |
| Stage 2, cross-check | second independent plane-wave DFT solver | code-to-code cross-validation of the central formation energy; the two solvers (+0.0147 and +0.016 eV/atom) agree to 0.002 eV/atom; tungsten BCC smoke test matches minus 12.76 eV/atom |
| SQS generation | mcsqs (Monte-Carlo objective) | 16-atom BCC special quasi-random structures whose correlation functions match the random alloy; fixed seed 20260726 |
| Stage 3, transport | OpenMC | Monte-Carlo transport of the fixed 14 MeV source normalized to 85.04 MW (design first-wall flux 5.63e14 n/cm2/s, BR-L2-A23); inventory evaluated at a bounding flux of 6.30e16 n/cm2/s (4.04e15 above 10 MeV) on a 175-group VITAMIN-J structure |
| Stage 3, inventory | FISPACT/ALARA-class inventory solver | coupled transmutation-decay (Bateman) inventory, 315 rows across 20 nuclides; waste class at NRC 10CFR61, clean palette clearable at 100 yr with a long-lived fraction of zero |
| Pipeline orchestration | KRONOS_TOOLKIT (KODEX) | the three-stage funnel, design-point and anchor set |

The heavy relaxations and cascades ran on a GPU high-performance-computing campaign; the reduced-order and inventory
post-processing ran on an in-house verification node, so that no reduced result enters the design record without a
reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the elemental-reference hull proxy of the stage-1 score, the finite-temperature
  free-energy basis of the single-phase claim, the single-spectrum nature of the stage-3 inventory).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The screen attrition is established by the CHGNet relaxations and the single-phase BCC acceptance test; the surrogate
error by the direct ML-versus-DFT comparison on matched geometries; the confirmed formation energies by the two-code
DFT agreement; and the activation outcome by the coupled transport and inventory. The convex-hull refinement, the
finite-temperature and experimental qualification, and the three-dimensional activation map are carried as open items
(see the honest gate).

## The honest gate
1. **A hull proxy, so the DFT confirm stage is load-bearing.** The stage-1 stability score is a formation energy against
   elemental references only, not a true convex-hull test against competing binary and intermetallic phases, so it can
   misrank near-degenerate compositions and, for off-BCC chemistries such as the Al-rich blanket lead, mis-state the
   magnitude by up to about 0.4 eV/atom. The DFT confirm stage is therefore load-bearing, not optional, and the
   confirmed formation energies are near-neutral: the honest current basis is that the leads are entropy-stabilised
   single-phase candidates within the acceptance band, not deeply enthalpy-bound compounds. Full thermodynamic
   qualification requires a finite-temperature free-energy calculation against competing phases and, ultimately,
   experimental single-phase confirmation, carried in the materials companions.
2. **A single-spectrum activation model.** The stage-3 activation calculation here is a single-spectrum, first-wall-flux
   inventory; the class boundaries would shift with the local spectrum, and the full three-dimensional rigorous-two-step
   shutdown-dose mapping is carried in the neutronics companion. Neither caveat weakens the method, whose value is that
   it surfaces both the surrogate error and the activation filter early, where they can steer the search, rather than
   late, where they would only invalidate it.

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

`scripts/KFE-058_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the CHGNet screen ranking, the measured surrogate offset, the DFT-confirmed leads,
  and the activation trajectory are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the low-activation alloy
  family, the radiation-tolerant flagship, the tantalum-free family, the beyond-DFT quantum-chemistry record, the
  uncertainty-quantification study, and the activation study; a human-readable `KFE-058_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative single author of the deposit record (P. I. Ford).

# Provenance & validation, KFE-037

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the structural displacement rate 9.78 dpa/fpy, the bare-wall rate 18.85 dpa/fpy, the helium-to-displacement ratio
12 appm/dpa, the swelling 0.024% and 0.017%, the peak sputter yield 1.35 x 10^-2 atoms/ion, the steady permeation flux
5.16 x 10^14 m^-2 s^-1).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the first-wall lifetime study, four independent
solvers driven by one frozen source term:

| Domain | Code | Role |
|--------|------|------|
| Neutron source term | OpenMC + DAGMC | CAD-faithful continuous-energy Monte Carlo on ENDF/B-VIII.0; the frozen 14 MeV first-wall spectrum and the 1.885 MW/m^2 wall load (the single common input to all four channels) |
| Displacement damage | SPECTRA-PKA + NJOY21 | primary-knock-on-atom recoil spectra from processed nuclear data, folded to NRT displacements (BR-L2-A24) |
| Cascade molecular dynamics | LAMMPS | 15 keV Fe-9Cr and W cascades counted by Wigner-Seitz analysis for the arc-dpa surviving-defect efficiency against the NRT references 108.8 and 52.7 (BR-L2-A24) |
| Bubble swelling | Xolotl + SPPARKS | rate-theory and kinetic-Monte-Carlo bubble kinetics in the dense-equilibrium-bubble closure (BR-L2-A26) |
| Sputtering | RustBCA + SRIM | binary-collision-approximation transport for the deuterium-on-tungsten yield, cross-checked against standard stopping-and-range tables (BR-L2-A27) |
| Tritium permeation | FESTIM | finite-element McNabb-Foster diffusion-trapping transport verified against the exact analytic two-layer steady solution (BR-L2-A25) |
| Design point | KRONOS_TOOLKIT (KODEX) | the frozen design-point anchor set (BR-L1-A10) |

No channel borrows another's result, so the displacement-limited ordering is an emergent finding rather than an
assumption. The physical flux is placed on an absolute basis by the design neutron wall load (1.885 MW/m^2) and neutron
power (67.79 MW). The Monte-Carlo and molecular-dynamics stages ran on a GPU high-performance-computing campaign; the
finite-element and rate-theory stages and the analytic cross-checks were evaluated on an in-house verification node, so
that no reduced result enters the design record without a reference check. No hardware model or vendor is named, and no
compute-cost figure is reported.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the quantity is reproduced on the frozen, independently re-run solver with any method condition
  stated plainly (for example the permeation steady flux verified against the analytic two-layer solution to seven
  significant figures, a condition and not a caveat).
- **Closed-demonstrated**: the named confirming calculation has restored the omitted channels or measured the quantity.

A result is retired only by its named confirming analysis, never by a reduced model alone. Two open items are carried as
honest, bounded statements. First and governing: the tungsten damage channel presently uses an elastic-only recoil
gap-filler because the primary-knock-on reduced library ships no tungsten recoil matrix, so the tungsten armor damage and
helium numbers are derived from elastic angular data folded with the armor-transmitted flux rather than a full
79-channel recoil matrix; the load-bearing structural rate 9.78 dpa/fpy is computed on the complete Fe-56 channel set and
is unaffected, and generating the tungsten recoil matrices is the designated follow-on. Second: the swelling uses a
reduced zero-dimensional van der Waals rate-theory model because the high-fidelity spatial bubble solver was disabled by
a build-time library incompatibility; the dense-bubble closure makes swelling robust and a lattice kinetic-Monte-Carlo
model corroborates the regime, with the high-fidelity run the designated arbiter. The dpa-to-failure criterion uses a
conservative embrittlement limit (a damage budget of order 20 dpa) rather than a measured wall lifetime; the mechanical
qualification that would replace the budget with measured strength, ductility and ductile-to-brittle-transition data is
the subject of the RAFM-steel qualification companion. None of these changes the ordering: displacement embrittlement
binds.

## Firewall (public-safe by construction)
This package is the **public engineering evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute
   descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor
   named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   on-axis field (8.0 T) and the peak centrepost field (16.84 T) are kept as the two distinct magnet systems they are.

`scripts/KFE-037_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the displacement-damage accumulation, the helium-to-displacement co-production and
  the four-channel ranking are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the activation companion, the neutronics source term, the
  centrepost life-limiter twin, the register, and the nuclear-data uncertainty record; a human-readable
  `KFE-037_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.

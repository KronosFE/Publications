# Provenance & validation, KFE-050

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its gate
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced it and the
conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for example the peak RAFM structural
temperature 516 C with a 34 C margin to the 550 C limit, the cumulative Palmgren-Miner fatigue damage 3e-6, the demountable-joint
fatigue life 1.09e6 cycles, the swelling 0.024% and 0.017% per full-power year, the tungsten sputter recession 0.1 to 0.3 mm/yr,
and the binding bulk displacement rate 18.85 dpa/fpy).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the thermomechanics-and-fatigue study, six modes solved on
independent solvers driven by one frozen design point:

| Domain | Code | Role |
|--------|------|------|
| Neutron source term | OpenMC + DAGMC | CAD-faithful continuous-energy Monte Carlo on ENDF/B-VIII.0; the frozen 14 MeV first-wall spectrum, the 1.885 MW/m2 wall load, the volumetric heating, the displacement cross-section and the helium generation (the common input to the coupled modes) |
| Conjugate heat transfer | finite-element CHT | peak RAFM structural temperature, the coolant down-select and the channel-depth constraint (BR-SX-15) |
| Thermoelastic stress & fatigue | FE structural / strain-life | thermoelastic stress and the Coffin-Manson-Basquin strain-life with Palmgren-Miner accumulation (QS-12) |
| Displacement damage | LAMMPS + NRT | 15 keV Fe-9Cr and W cascades counted by Wigner-Seitz analysis for the arc-dpa surviving-defect efficiency against the NRT references 108.8 and 52.7; the bulk 18.85 dpa/fpy anchored to the wall loading (BR-L1-A13, BR-L2-A24) |
| Bubble swelling | rate theory + KMC | helium-bubble rate theory closed by a van der Waals equation of state, in the dense-equilibrium-bubble closure, corroborated by a kinetic-Monte-Carlo model (BR-L2-A26) |
| Sputtering | RustBCA + SRIM | binary-collision-approximation transport for the Bohdansky tungsten sputter yield, cross-checked against standard stopping-and-range tables (AG-CX-27) |
| Design point | KRONOS_TOOLKIT (KODEX) | the frozen design-point anchor set (BR-L1-A13) |

No mode borrows another's result, so the displacement-limited ordering of the lifetime minimum is an emergent finding rather than
an assumption. The physical flux is placed on an absolute basis by the design neutron wall load (1.885 MW/m2) and neutron power
(67.79 MW); the displacement source is anchored to the wall loading rather than to an uncollided flux scalar, and the archived
flux normalisation was audited and corrected without changing the wall-anchored dpa (BR-SX-02). The Monte-Carlo and
molecular-dynamics stages ran on a GPU high-performance-computing campaign; the finite-element and rate-theory stages were
evaluated on an in-house verification node, so that no reduced result enters the design record without a reference check. No
hardware model or vendor is named, and no compute-cost figure is reported.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the quantity is reproduced on the frozen, independently re-run solver with any method condition stated
  plainly (for example the peak structural temperature mesh-converged to below 0.5 C between successive refinement levels, a
  condition and not a caveat).
- **Closed-demonstrated**: the named confirming calculation has resolved the reduced model or measured the quantity.

A result is retired only by its named confirming analysis, never by a reduced model alone. Two open items are carried as honest,
bounded statements. First: the helium-swelling values use a reduced zero-dimensional van der Waals rate-theory model; the dense-
bubble closure makes the swelling robust, and a lattice kinetic-Monte-Carlo model corroborates the regime, but the high-fidelity
cluster-dynamics arbiter (Xolotl-class) remains the arbiter for nucleation density and any vacancy-void augmentation. Second: the
reported temperature profile is a one-dimensional heat-path reduction pinned to the two-dimensional conjugate-heat-transfer anchor;
a full three-dimensional thermomechanical pass on the as-built vacuum-vessel heat path is the designated follow-on. The
dpa-to-replacement criterion uses a conservative embrittlement budget of order 20 dpa rather than a measured wall lifetime; the
mechanical qualification that would replace the budget with measured strength, ductility and ductile-to-brittle-transition data is
the subject of the RAFM-steel qualification companion. None of these changes the ordering: bulk displacement damage binds.

## Firewall (public-safe by construction)
This package is the **public engineering evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content beyond the
   public canon timeline appears; economics is reported separately and is not part of this deposit. The on-axis field (8.0 T) and
   the peak centrepost field (16.84 T) are kept as the two distinct magnet systems they are, and the breeder centrepost and the
   burner plug coil are never conflated.

`scripts/KFE-050_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results scorecard,
  dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the lifetime-mode margins, the coolant-channel thermal map and the fatigue strain-life are
  shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the neutron-damage-lifetime companion, the neutronics source term, the
  vacuum-vessel structural mechanics, the centrepost life-limiter twin, and the register; a human-readable `KFE-050_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon verifier.

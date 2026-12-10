# Provenance & validation, KFE-107

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point
(I_p 9.656 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0,
triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T; BR-L1-A7). The synthesis anchors are the
neutron source strength and invariance (S_n 3.009e19 n s^-1, neutron power 67.8 MW, wall load 1.885 MW m^-2, damage rate
18.85 dpa fpy^-1, and the source-strength / centrepost-life product fixed to a per-cartridge budget; BR-L1-A2,
BR-L1-A13), the centrepost life and swap cadence (0.21 fpy and about 4.9 swaps fpy^-1 at the design point, 0.46 fpy at
mid-current; BR-SX-16, BR-SX-12), the shield-life trade (fast fluence from 2.9e25 to 1.7e23 m^-2 fpy^-1 and life from
0.003 to 0.58 fpy across 0 to 45 cm of inboard tungsten-carbide shield, allowable fluence near 1e23 m^-2; BR-L1-A13b),
the free-boundary equilibrium and MHD margins (q95 2.90, beta_N 2.13, n=1 kink margin 1.15 to 1.31x; BR-L1-A12,
BR-L2-A19), the admissible current window and its control-barrier certification (window [8.779, 9.656] MA with the
q95 / MHD edge at the floor and the centrepost fluence setting the ceiling; KX-L1-A21), and the
tritium-startup margin (net 3.17 kg yr^-1 against the 1.87 kg yr^-1 requirement at the floor, a 1.70x margin, binding
only near 6.1 MA; KX-L1-A21).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for this synthesis:

| Domain | Code | Role |
|--------|------|------|
| Power balance and source strength | Kronos reduced-order toolkit | 0-D global power balance closed by a 1-D flux-surface-averaged transport model on a uniform radial grid; source strength, gain, and the window edges by bisection on each gate constraint |
| Neutron transport, damage, fluence | OpenMC with DAGMC | continuous-energy Monte-Carlo transport on ENDF/B-VIII.0; wall load, NRT-dpa and the centrepost fast-fluence shield scan, 2e8 histories per configuration to a sub-0.5 percent tally error |
| Free-boundary equilibrium and MHD | FreeGS / FreeGSNKE | free-boundary Grad-Shafranov on a 129x129 grid to a 1e-6 flux residual; the q95 / current mapping and the Mercier, ballooning and n=1 external-kink margins |
| Turbulent-transport confinement basis | CGYRO with a TGLF/TGYRO cross-check | the negative-triangularity turbulence suppression that underwrites the operating point, cross-validated by two gyrokinetic codes |
| Window control certification | control-barrier-function quadratic program | the minimally-invasive quadratic program that keeps the closed loop forward-invariant inside the admissible set, verified from seeded initial states |

The reduced-order power balance and the control-barrier solver are light and run on an in-house verification node; the
heavy Monte-Carlo transport, free-boundary and gyrokinetic solves ran on a GPU high-performance-computing campaign. No
hardware model or vendor is named, and no economic quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Reproduced / constructed**: the result holds on the frozen, independently reproduced solves (the source-strength
  invariance, the design anchor, the damage rate, the shield-life trade, the free-boundary equilibrium, the admissible
  window, the control-barrier forward invariance, the tritium margin, and the density-limit finding), each checked
  against the public canon freeze and reproduced against an independent library implementation with recorded input
  hashes.
- **Deferred / acceptance-gated target**: a named refinement that has not yet closed on the design geometry (the n=1
  external-kink margin awaiting a full DCON/MARS eigenvalue solve, BR-L2-A19; and the about 2 cm centrepost
  radial-budget reconciliation that fixes the exact ceiling, BR-SX-16).

The invariance is checked numerically: the product of source strength and centrepost life is constant across the design,
high-Q, off-duty-peak and mid-current register operating points to within the quoted precision, and the swap cadence is
the reciprocal of the life.

## The honest gate
One honest gate bounds the ceiling, with two secondary items noted for completeness.
1. **The fluence ceiling is shield-budget-limited (BR-SX-16).** The ceiling current is set by the inboard-shield
   thickness that fixes the allowable fluence over the centrepost flux, and that shield competes for the same inboard
   radial space as the centrepost conductor and the inboard breeding. The current design carries an about 2 cm
   centrepost radial-budget overrun; reconciling it will move the allowable fluence and hence the exact position of the
   ceiling. Until it closes, the ceiling should be read as the frozen-point value with an about 2 cm shield sensitivity.
2. **The n=1 external-kink margin (BR-L2-A19)** is presently a reduced metric (1.15 to 1.31x against the no-wall Troyon
   limit) awaiting a full DCON/MARS eigenvalue solve. Its q95 = 2.7 edge maps to about 10.7 MA, above the fluence ceiling; it is beta headroom,
   not a beta wall.
3. **The 1.70x tritium margin** is quoted at the design blanket recipe and would shrink under a leaner recipe. It
   remains non-binding across the window.

None changes the qualitative synthesis: the invariance, the binding set, and the design point at the ceiling.

## Firewall (public-safe by construction)
This package is the **public operating-window evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, mechanism, scaling, bound, and verdict are published. Compute descriptions
   are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is a 14 MeV neutron source with a fuel mission and no net-electricity claim;
   the gain Q 3.076 and the fusion power 85.04 MW are fusion-performance quantities, not an electricity claim. The burner
   (Aegis and MetroVolt) is a separate machine. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are
   held distinct throughout; conflating the two fields would corrupt both the fluence ceiling and the current window, so
   keeping them separate is load-bearing. No supply-chain, blueprint, or roadmap content beyond the public canon
   timeline appears; economics and siting are reported separately and are not part of this deposit.

`scripts/KFE-107_verify_canon.py` asserts the public canon is present and the competing-interests line is exact and
singular.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the invariance operating points, the admissible window ledger, the shield-life trade and the
  tritium-margin curve are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the Hyperion platform, the CAD-faithful neutronics
  source term, the centrepost remaining-useful-life prognostics, the two-code turbulence confinement basis, the
  red-team of the binding gates, the swap-logistics and radial-budget reconciliation, the fleet-availability study, and
  the verification backbone; a human-readable `KFE-107_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).

# Provenance & validation, KFE-108

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Every headline is a **conservative reduced-order screening bound** and
a ranked alternative, not a banked high-fidelity result: the bound states a guaranteed direction and a conservative
magnitude, and its role is to point high-fidelity computation at the promising region of the design space. Full
precision is not claimed beyond the public canon rounding (for example the current-drive burden 118.5 MW falling to
50 MW, the net TBR upper bound 1.204, the reduced-standoff test rate about 19.7 dpa/fpy, and the plug-density ratio
falling from 16 to about 3.5 or to about 1.0).

## The formal method
The red-team is stated as a min-max feasibility program. Each engineering requirement is a normalised gate function
g_k with the convention g_k >= 0 means pass; feasibility is the intersection of the gate half-spaces and the strength of
a candidate point is its worst single gate m = min_k g_k. With the mission anchors held fixed, the adversarial dual seeks
the admissible move that maximises the weakest gate, m* = max_p min_k g_k. Each candidate is bounded with a reduced-order
surrogate constructed to be conservative, g_RO <= g, so a surrogate pass is a sufficient condition for a true-gate pass
(the screening-bound property). This is what licenses a cheap model to make a rigorous one-sided statement.

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the red-team:

| Domain | Code | Role |
|--------|------|------|
| Reduced-order gate evaluator | KRONOS_TOOLKIT (KODEX) | 0-D/1-D breeder power-particle balance (fixed-point, Picard relative residual below 1e-6) reproducing Q 3.076, P_fus 85.04 MW, I_p 9.66 MA; and the 0-D tandem-mirror Pastukhov-plug balance reproducing the burner anchors |
| Adversarial min-max search | KRONOS_TOOLKIT (KODEX) | projected bottleneck ascent on the fixed-mission-anchor manifold (Latin-hypercube plus Sobol/Saltelli seeding, derivative-free Nelder-Mead with a margin-equalisation schedule); first-order and total Sobol indices on a 40,000-sample design |
| Confinement basis (W1) | nonlinear gyrokinetics (CGYRO) | negative-triangularity turbulence suppression that underwrites the advanced-point confinement (ion-scale 38 to 42 percent, electron-scale 79 to 80 percent, 56 to 66 percent across collisionality) (BR-L2-A1c) |
| Tritium anchors (W2) | OpenMC + DAGMC | CAD-faithful Monte-Carlo neutron transport: net TBR 1.026 for the literal recipe and 1.0537 for the CAD centrepost scan (BR-L1-A5, BR-SX-12) |
| Plug microstability (burner) | particle-in-cell (WarpX) | the DCLC loss-cone mode at n_p/n_c = 16 is bare-unstable but stabilised by a maintained warm-plasma fraction, bounding the plug operating point (HX-23) |
| Beta headroom (W1) | free-boundary equilibrium (FreeGS / FreeGSNKE) | poloidal-beta anchor 0.371 and the Troyon and external-kink margins (no-wall Troyon below about 2.8, binding external-kink margin 1.15 to 1.31x) (BR-L1-A12) |
| Confinement cross-check | quasilinear TGLF | reproduces the negative-triangularity suppression (36.8 percent mean, up to 60 percent) (HX-17) |

No gate borrows another's result where an independent library exists: the linear gyrokinetic spectrum is byte-identical
to the bundled reference, and the independent-library gate reproduction and the byte-for-byte provenance catalogue are
documented in the companion verification records (KFE-104, KFE-106). The high-fidelity anchors that verify the screening
bounds ran on a GPU high-performance-computing campaign; no hardware model or vendor is named, and no compute-cost figure
is reported.

## Validation standard
Three explicit verdict tiers, never conflated:
- **reproduced**: the anchor is re-run on the frozen, independently re-run solver and matched (for example the
  design-point balances, the CGYRO suppression, the Sobol indices).
- **screening-bound**: a conservative reduced-order bound satisfying g_RO <= g, promoted to high-fidelity validation; a
  direction and magnitude, not a banked result (the four closures).
- **open**: a gate the analysis opens rather than closes.

The one open gate is the **rotational (interchange) stability** of the centrifugal alternative at reactor scale
(AG-DR-03): removing the electrostatic plug by supersonic rotation trades a known gate for a new one, and the
velocity-shear and curvature balance that must stabilise a reactor-scale supersonically rotating column is not resolved
by a reduced-order model. Beyond it, the W1 advanced point awaits a self-consistent transport-and-current-drive
calculation, the W2 stack awaits three-dimensional neutronics, and the plug alternatives await kinetic and stability
validation. None is a banked result.

## Firewall (public-safe by construction)
This package is the **public engineering evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute
   descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor
   named.
2. **Scope-level.** No net-electricity claim is made for the breeder, which is a strategic 14 MeV neutron source; no
   supply-chain, blueprint, or roadmap content beyond the public canon timeline appears; economics is reported
   separately and is not part of this deposit. The breeder centrepost (16.84 T) and the burner plug (26.49 T) are kept
   as the two distinct magnet systems they are and are never conflated.

`scripts/KFE-108_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the binding-margin map, the W1 current-drive bars, the W2 tritium-closure stack and the burner
  plug-density alternatives are shipped as CSV and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the confinement, current-drive, ideal-MHD, tritium-breeding,
  thermal-barrier, sloshing-ion-Pareto, two-code-cross-validation and verification companions, and the register; a
  human-readable `KFE-108_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.

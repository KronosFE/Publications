# Provenance & validation, KFE-047

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the target-temperature collapse 14.4 to 5.28 to 1.05 eV, the onset density ratio 31.0 against a one-dimensional
arbiter of about 27, the tungsten tolerance 0.19 MW per ppm, and the core radiation budget 4.670 MW).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the detachment-control problem is a verification
ladder of complementary solvers, each carrying a fidelity tier and cross-checked against its neighbours:

| Domain | Code | Role |
|--------|------|------|
| 2-D edge solve | UEDGE | the converged two-dimensional edge fluid detachment scan (target 14.4 / 5.28 / 1.05 eV; onset ratio 31.0, BR-L2-A21) |
| Impurity radiation | radas / ColRadPy / ADAS | coronal-equilibrium cooling curves and the tungsten tolerance (argon about 13x core-to-edge contrast; 0.19 MW per ppm; BR-L2-A29) |
| Core radiation | cfspopcon | the zero-dimensional systems point, the core radiation budget 4.670 MW and the collapse boundary (BR-L2-A30) |
| Super-X target load | reduced 2-D edge proxy (Eich width) | the heat-flux width 0.21 mm, the parallel flux 27.4 GW/m2 and the attached-to-Super-X ladder 1370 to 171 MW/m2 (HX-14) |
| Seed budget | Lengyel / ADAS | the radiated-fraction window 0.90 to 0.94 and the detachment onset near 91% (HX-15) |
| Equilibria | FreeGS (free-boundary Grad-Shafranov) | the double-null surface-load split 8.0 to 4.4 MW/m2 (BR-CX-02) |
| Stacked closure | Monte-Carlo sampler (N = 4000) | the stacked-lever seed ladder 6.4% to 0.5% or less (BR-L2-A11-SUM, BR-SX-09) |
| Sputter / erosion | RustBCA / SRIM | the deuterium-on-tungsten sputter yield 1.35e-2 atoms per ion (BR-L2-A27) |
| Control model | reduced-order control (two-point feedforward, PI + anti-windup, reference governor, control-barrier QP) | the closed-loop detachment hold and the guard clip (CTRL-FRONT, CTRL-GUARD) |
| 2-D arbiter | SOLPS-ITER + EIRENE | the full-fidelity two-dimensional arbiter, built on the frozen breeder equilibrium, grid-topology-blocked (BR-L2-A11b-s3) |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The solves are scored against one common breeder design point (Q 3.076, P_fus 85.04 MW, delta -0.30, I_p 9.66 MA,
centrepost 16.84 T). The detachment picture is established by the converged UEDGE scan and cross-checked against an
independent one-dimensional two-point arbiter, whose onset density ratio agrees to within 15%. All runs use the frozen
design point and a fixed random seed. The heavy first-principles and Monte-Carlo work (the two-dimensional edge solve,
the atomic-data cooling curves, the binary-collision sputtering and the N = 4000 stacked-closure sampler) ran on a GPU
high-performance-computing campaign; the fast, analytic control-side numerics (the two-point feedforward, the
reference-governor projection and the scalar control-barrier quadratic program) ran on an in-house node so the
protective loops never contend with the fleet. No cost figures are reported anywhere, and no hardware model or vendor is
named.

## Validation standard
Three explicit verdict tiers, never conflated:
- **Reproduced**: a frozen register result re-run from frozen inputs and matched (the detachment scan, the cooling
  curves and tungsten tolerance, the heat-flux ladder, the double-null split, the seed ladder, the sputter yields, the
  blanket margin, the design point).
- **Model-demonstrated**: a reduced-order closed-loop result calibrated to the frozen anchors, a demonstration of the
  control law and a pre-registered target for the confirming high-fidelity solve, not a plant measurement (the front
  regulator hold through a +35% transient; the radiative-collapse guard clip on the collapse boundary).
- **Deferred**: a strengthening or scheduled item named openly, not yet a completed production number.

A control criterion is retired only by its named retirement path, hardware-in-the-loop on the digital twin and then the
plant, never by analysis alone. The one open physics item is carried as an honest, binding statement: the confirming
two-dimensional SOLPS-ITER solve on the stacked Super-X equilibrium is built (geometry and full deck) but
grid-topology-blocked (BR-L2-A11b-s3); the present UEDGE result and the one-dimensional arbiter bracket its expected
answer, and nothing is fabricated in its place.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute
   descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor
   named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder is kept distinct from the D-3He tandem-mirror burner, which is a separate machine in a separate fuel cycle and
   is named by function throughout.

`scripts/KFE-047_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the UEDGE detachment scan, the cooling-curve and tungsten-tolerance budget, the
  heat-flux and seed ladders, and the reduced-order closed-loop trajectories are shipped as CSV/JSON and rendered as
  inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the stacked detachment
  portfolio, the concept down-select, the collisional-radiative impurity-radiation study, the Greenwald-limit study, the
  certified control-barrier safety filter and the real-time control suite; a human-readable `KFE-047_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.

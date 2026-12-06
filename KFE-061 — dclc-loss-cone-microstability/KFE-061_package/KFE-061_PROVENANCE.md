# Provenance & validation, KFE-061

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. The headline anchors are the frozen plug operating point (midplane
field 17 T, hot-ion density 4.16×10²¹ m⁻³, T_⊥ 90 keV, T_∥ 45 keV, anisotropy 2.0, mirror ratio 4.61, loss-cone
half-angle 27.76°, ω_pi/Ω_ci 73.7, β_⊥ 0.52), the DCLC stabilization knee ((L_n/ρ_i)_c 25.3 at the 6.25% design fill),
the residual AIC growth (γ/Ω_ci 0.037), and the energetic-stabilizer quench (0.037 → 0.024 → 0.011 → suppressed).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the plug microstability map:

| Domain | Code | Role |
|--------|------|------|
| DCLC / AIC marginal boundary | grid-based kinetic dispersion solver (LEOPARD-class) | evaluates the full magnetized susceptibility for arbitrary gyrotropic distributions; locates the complex roots of the electrostatic flute-mode and parallel electromagnetic dispersion relations; reference of record for the γ = 0 boundary (anchor BU-L2-A5) |
| First-principles cross-check | WarpX electromagnetic particle-in-cell | 1D3V loss-cone plug simulation; resolves DCLC and AIC from first principles; independent cross-check of the dispersion result (anchor BU-L2-A7 / AG-CX-07) |
| AIC second implementation | Smilei particle-in-cell | independent second PIC code for the anisotropy-driven AIC branch; agrees with WarpX at γ/Ω_ci ≈ 0.037 |
| Energetic-stabilizer sweep | WarpX particle-in-cell (anisotropy runs) | monotonic quench of the AIC residual with the energetic-stabilizer fraction (anchor AG-CX-03) |

The dispersion solver maps the two-parameter (f_w, L_n/ρ_i) boundary cheaply and densely; the PIC runs anchor the map
at first-principles fidelity where it matters (the knee and the AIC residual). The reduced-order dispersion result and
the PIC result are required to agree within model accuracy before either is admitted to the register. The susceptibility
integrals are evaluated on a velocity-space grid with the harmonic sum truncated at |n| ≤ 64 (residual Bessel term below
10⁻⁸), the roots found by a global argument-principle sweep followed by Newton polishing to |D| < 10⁻¹⁰, and the marginal
fraction bracketed by bisection to Δf_w < 0.05%. The PIC runs resolve the flute wavelength with cell size ≤ ρ_i/8, the
cyclotron period with Ω_ci Δt ≤ 0.05, and 10³ to 10⁴ macroparticles per cell. The heavy sampling and kinetic solves ran
on a GPU high-performance-computing campaign; no hardware model or vendor is named.

## Validation standard
Three verification tests gate the solver, each stated plainly:
- **Analytic reproduction.** For a pure Maxwellian plasma the solver reproduces the analytic susceptibility to
  ≤ 1.2×10⁻⁶ and returns no growing root (quadrature and root-finder confirmed).
- **Grid convergence.** The DCLC growth rate is converged in the velocity grid (doubling changes γ_max by < 0.3%) and,
  in PIC, in cell size (ρ_i/8 → ρ_i/16 changes γ by < 2%) and particle count (doubling changes γ by < 1.5%, consistent
  with PIC thermal noise).
- **Cross-code agreement.** The reduced dispersion gives a DCLC γ = 0 warm-fill threshold of 5.9%, reproducing the
  dispersion-plus-PIC result of 6.25% (= 1/16) within model accuracy, and the AIC residual agrees between the two PIC
  implementations at γ/Ω_ci ≈ 0.037.

The boundary and the residual are **closed-on-model** by the verified solver and the PIC cross-check. The plugged-mirror
hardware demonstration of the plug itself is a separate retirement test, carried in the burner design-space and control
companions.

## The honest gate
1. **The DCLC gate is a marginal pass, on the knee.** The 6.25% design fill crosses γ = 0 at (L_n/ρ_i)_c 25.3, clearing
   DCLC only for plug-edge gradients broader than 25.3 and leaving an on-knee residual of about 0.034 Ω_ci at the
   demanding gradient (L_n/ρ_i ≈ 25). It is reported as marginal, not as comfortably stable.
2. **The plug-edge gradient scale L_n/ρ_i is an input, not an output.** It is set by edge-transport profiles that a
   separate transport calculation must supply; the marginal pass is conditional on L_n/ρ_i ≥ 25.3.
3. **A residual AIC branch remains after the warm fill.** The anisotropy-driven γ/Ω_ci ≈ 0.037 is a managed plug-gate
   caveat, removed by an energetic kinetic stabilizer (f_s ≈ 0.3 to 0.45), not a showstopper.
4. **The plug-potential requirement is a separate gate.** That the plug can raise a sufficient ambipolar potential is a
   distinct binding gate, not addressed or retired here.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information.
2. **Scope-level.** The burner (Aegis and MetroVolt) is the power machine; the breeder (Hyperion) is a separate machine
   with a fuel mission and makes no net-electricity claim. The plug microstability gate treated here is separable from
   the burner neutron-source performance (neutron fraction 5.44%). No supply-chain, blueprint, or roadmap content beyond
   the public canon appears; economics is reported separately and is not part of this deposit. The product lines are
   named by function throughout.

`scripts/KFE-061_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the DCLC marginal boundary, the residual-AIC sweep and the energetic-stabilizer quench are shipped as
  CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the Aegis housing, the design-space map, the plug
  coil, the sloshing-ion potential, the end-cell stabilizer, the control suite, and the verification companion; a
  human-readable `KFE-061_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative two authors of the deposit record (P. I. Ford and G. L. Kulcinski).

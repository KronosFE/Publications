# Provenance & validation, KFE-062

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the engineering gain Q_E 1.318 at the self-consistent electron temperature T_e* 89.72 keV; the fusion power
4298.5 MW and neutron fraction 5.44 percent; the reabsorbed synchrotron loss 1803.04 MW and total radiated power
2546.14 MW at radiated fraction 0.592; and the universal reabsorption coefficient 24.74579, reproduced to 2.6e-15).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the burner synchrotron transport:

| Domain | Code | Role |
|--------|------|------|
| Power balance / maximum-Q_E solve | KRONOS_TOOLKIT mirror evaluator (solve_mirror) | couples reactivity, bremsstrahlung and three-model electron-cyclotron transport; bounded Brent search for the maximum-Q_E temperature; reference Q_E 1.318, P_fus 4298.5 MW, phi_i 248.75 keV, T_e* 89.72 keV |
| Fusion reactivities | Bosch-Hale parametrisation | Maxwellian-averaged reactivities by adaptive Gauss-Legendre quadrature to a relative tolerance 1e-8 |
| Bremsstrahlung | relativistic term with Xie cross-check | 743.10 MW, independently cross-checked to plus 2.3 percent (760.21 MW) |
| Electron-cyclotron transport | CYTRAN-class harmonic-resolved algorithm (AFJ reflective-cavity) | reflective-cavity integral over a relativistic Maxwell-Juttner distribution on a 64-node angular and 128-node momentum quadrature; three closures (optically thin 66,677 MW, Trubnikov 918.59 MW, adopted AFJ 1803.04 MW) |
| Warm-fill microstability | particle-in-cell (WarpX-class) | drift-cyclotron-loss-cone and Alfven-ion-cyclotron branches setting the warm-fill constraint on the density set |

The heavy sweeps and kinetic solves ran on a GPU high-performance-computing campaign; the reduced-order power balance was
cross-checked against the harmonic-resolved transport, so that no reduced result enters the design record without a
reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the 0-D nature of the power balance, the representative central-cell profile, the
  reflective-cavity closure of the radiation transport).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The radiated-power budget, the three-closure spread, the maximum-Q_E temperature and the size scaling are
closed-on-model by the verified evaluator and the harmonic-resolved transport, with the universal coefficient reproduced
to machine precision as the internal verification anchor. The first-wall reflectivity floor and the two model limits are
carried as open items (see the honest requirement).

## The honest requirement
1. **The first wall must be a high-reflectivity synchrotron mirror.** Because the reabsorbed synchrotron power scales as
   the square root of (1 minus the wall reflectivity), net-breakeven closure requires a first-wall power-reflectivity
   R_wall above about 0.83 (register serial AG-DR-01); a reflectivity of 0.90 returns 1904 MW against the 1803 MW design
   value. Below the floor the synchrotron loss overwhelms the direct-conversion stream and Q_E drops below unity. The
   wall does double duty as plasma-facing surface and synchrotron mirror and must stay reflective under erosion,
   redeposition and neutron damage.
2. **The transport calculation sets the operating temperature on a reduced-order 0-D power balance** with a
   representative central-cell profile; it does not by itself establish the plug-gated confinement closure of the
   machine, which is treated in the companion mirror-physics papers.
3. **The finite-mirror end factor is an analytic bracket on the open-end geometry**, not a full three-dimensional
   reflective-cavity solve; a 3-D solve for the true mirror geometry is the natural follow-on.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information.
2. **Scope-level.** The burner (Aegis and MetroVolt) is the power machine and carries the engineering-gain story; the
   breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. No supply-chain,
   blueprint, or roadmap content beyond the public canon timeline appears; economics is reported separately and is not
   part of this deposit. The product lines are named by function throughout.

`scripts/KFE-062_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the radiated-power budget, the three synchrotron closures, the maximum-Q_E sensitivity, the
  optical-depth and size-scaling curves, the wall-reflectivity gate and the breeder-burner contrast are shipped as
  CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the Aegis housing, the direct converter, the
  advanced-fuel scorecard, the design-space mapping, the DCLC microstability study, the recirculation closure, and the
  cross-machine uncertainty analysis; a human-readable `KFE-062_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative single author of the deposit record (P. I. Ford).

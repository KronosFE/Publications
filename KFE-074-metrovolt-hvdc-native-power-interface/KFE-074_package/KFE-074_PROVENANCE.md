# Provenance & validation, KFE-074

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The plant boundary is the charged axial end-loss the converter intercepts
(2719.7 MW), the ion-confining potential (248.75 keV), the engineering gain (Q_E 1.318) and the neutron fraction
(5.44 percent), outputs of the reduced-order tandem-mirror power balance (BU-L1-A1, BU-L1-A10). The interface anchors
are the HVDC-native share (P_DEC 1332.7 MW, chi_DC 42 to 54 percent across eta_DEC 0.49 to 0.70; MV-L1-A3), the
conversion cascade (2 to 3 vs 4 to 5 stages, 96.5 vs 93.2 percent delivered, advantage 1.035; MV-L1-A3), the
gross-to-net amplifier (A = Q_E/(Q_E - 1) = 4.14 at Q_E 1.318; MV-L1-A1), the ramp gap (64 to 212 times; MV-L1-A3) and
the 800 V bus regulation (dip 0.85 percent, settle 2.5 ms; MV-L1-A3). The central-cell and plug-coil fields are
5.50 T and 26.49 T (KX-L1-A15).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the interface:

| Domain | Code | Role |
|--------|------|------|
| Reduced-order power balance | KRONOS_TOOLKIT reduced-order tandem-mirror solver | Pastukhov-plug power balance at the M-45 design point; sets the frozen plant boundary (P_ax 2719.7 MW, phi_i 248.75 keV, Q_E 1.318); reproduced byte-for-byte against the register anchors |
| Interface and control | KRONOS_TOOLKIT electromagnetic-transient-class interface and control solver | electrical split, conversion cascade, recirculation amplifier, and the 800 V direct-current-bus control loop; bus ODE on an implicit backward-differentiation integrator; PI, dump and storage controller co-simulated at the switching rate; design space swept over of order 1e4 configurations |
| Kinetic context | WarpX / SMILEI particle-in-cell | exhaust energy spectrum at the mirror ends that sets the collector tiers |
| Neutronic context | OpenMC with DAGMC CAD geometry | end-duct radiation streaming that constrains the collector environment |

The heavy reduced-order, interface, particle-in-cell and neutron solves ran on a GPU high-performance-computing
campaign. No hardware model or vendor is named, and no economic quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the one-dimensional electromagnetic-transient-class model of the bus control loop, which
  establishes the regulation behaviour and the buffer sizing).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The HVDC-native split, the conversion cascade, the gross-to-net amplifier, the ramp gap and the millisecond bus
regulation are closed-on-model by the named solvers. The converter efficiency assumption and the fast direct-current
fault-breaking are carried as open items (see the honest gate).

## The honest gate
1. **The converter efficiency is an assumed module constant.** eta_DEC is not a first-principles output: the register
   carries 0.70 near the top of published venetian-blind experience (BU-L1-A10), and the Tier-2 freeze adopts the
   conservative canonical 0.49. Every efficiency-sensitive quantity, the HVDC-native share and the absolute HVDC power,
   inherits that assumption, which is why the share is reported as a band. The architectural results, the stage count,
   the voltage class, the load-following partition, and the amplifier A = Q_E/(Q_E - 1), do not depend on eta_DEC.
2. **The interface inherits the plasma-side plug-density requirement** that gates the burner operating point, closed in
   the companion power-balance papers.
3. **The direct-current choice moves the fault-protection burden to fast direct-current breaking:** a direct-current bus
   implies about 160 kA per-zone prospective fault current and a required clearing time of order 5 microseconds, the
   subject of the sibling power-delivery study and the honest cost of the direct-current choice.

## Firewall (public-safe by construction)
This package is the **public power-interface evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The burner (Aegis and MetroVolt) is the power machine and carries the net-electric story; the
   breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The burner and
   breeder magnets are held distinct throughout; no interface result borrows a centrepost number. No supply-chain,
   blueprint, or roadmap content beyond the public canon timeline appears; economics, siting and service-level content
   are reported separately and are not part of this deposit. The product lines are named by function throughout.

`scripts/KFE-074_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the HVDC-native share, the conversion cascade, the gross-to-net amplifier, the 800 V bus step response
  and the timestep convergence are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the MetroVolt burner closure, the direct converter,
  the recirculation-resolved Q_E closure, the collector-physics and architecture studies, the data-center integration
  companion, and the power-delivery topology study; a human-readable `KFE-074_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).

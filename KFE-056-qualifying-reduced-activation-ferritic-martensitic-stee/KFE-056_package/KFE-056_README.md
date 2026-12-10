# KFE-056: Qualifying Reduced-Activation Ferritic-Martensitic Steel for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.49.
DOI **10.5281/zenodo.24546867** (supersedes 10.5281/zenodo.22645887).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A machine-specific structural qualification of reduced-activation ferritic-martensitic (RAFM, EUROFER/F82H-class
Fe-9Cr-W-V-Ta) steel against the coupled load set of **Hyperion**, the compact negative-triangularity
spherical-tokamak breeder. The structural steel of a breeding blanket is the one component that must survive every load
at once: coolant-temperature strength, retained ductility after displacement damage, resistance to helium-driven
swelling, and, the requirement unique to fusion, decay to a hands-on waste class within a human timescale. Rather than
test the alloy against a generic specification, this record writes four governing models as explicit equations and
evaluates them on the breeder's own numbers: at the Hyperion first wall the neutron wall load is **1.885 MW/m2**, the
displacement rate is **18.85 dpa per full-power year**, and transmutant helium accumulates at about **226 appm per
full-power year** in the Fe-9Cr structure. The RAFM structure closes on every gate simultaneously.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Thermal gate, serial BR-SX-15.** In the self-cooled lithium blanket the structure peaks at **516 C**, a **34 C**
  margin below the approximately **550 C** thermal-creep limit. The helium-cooled HCPB-style variant reaches **712 C**
  as configured and fails thermally; it is admissible only for a first-wall channel depth at or below 6 mm at a pitch at
  or below 15 mm. The thermal gate selects the self-cooled lithium blanket.
- **Ductility gate, serial BR-SX-05.** A density-functional elastic screen of the Fe-Cr-V-W family is Born-stable and
  ductile, with Pugh ratios **B/G 1.83 to 2.22** against the **1.75** ductile threshold; the underlying formation
  energies reproduce the high-performance-computing reference to **0.0 meV/atom**.
- **Swelling gate, serial BR-L2-A26.** Helium-driven swelling is **0.017 percent** for the Fe-9Cr structure and
  **0.024 percent** for the tungsten armour at 226 appm He per full-power year, two orders of magnitude below the 1 to
  5 percent concern band and not life-limiting; two independent methods agree (bubble number density 2.3e23 per m3, mean
  bubble radius 0.63 nm).
- **Activation gate, serial BR-L1-A10.** A full-chain ALARA activation calculation over a two-FPY exposure places every
  blanket component **at or below waste Class C**, with **no greater-than-Class-C** waste; only tritium pushes any
  component past Class A. The walk-away decay heat (BR-L1-A9) falls from 0.95 MW at one second to 95 kW at one day, with
  the passive rejection path below 710 C.
- **DBTT shift (model estimate), serial BR-SX-15.** At an irradiation temperature of 516 C, deep in the thermal-recovery
  regime above the approximately 385 C knee, the modelled ductile-brittle transition shift is small, so irradiation
  embrittlement is not the governing failure mode. This is a model estimate from the published irradiation-temperature
  dependence, not a frozen Kronos anchor.
- **Design point and loading, serials BR-L1-A12, BR-L1-A13, BR-L2-A24, BR-L2-A26.** I_p 9.66 MA, B_0 8.0 T, centrepost
  16.84 T, R_0 1.20 m, aspect ratio 2.5, delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW; first-wall neutron load
  1.885 MW/m2, displacement 18.85 dpa/fpy, transmutant helium about 226 appm/fpy; NRT displacements per 15 keV cascade 108.8 (Fe) and 52.7 (W), dimensionless, at E_d 40 eV (Fe, ASTM E521) and 90 eV (W).

## The honest findings
Two open items are carried openly. This is a computed qualification at the operating point, not a measured material
qualification. First, the elastic screen is **reduced-order**: it establishes Born stability and the Pugh ratio from
computed bulk and shear moduli, not from the full anisotropic elastic-constant tensor C_ij by finite strain. The
complete C_ij computation is the one named next step, and, given that the formation energies already reproduce the
reference to 0.0 meV/atom, it is expected to confirm rather than overturn the ductility ranking. Second, the DBTT shift
is reported as a **model estimate** from the published irradiation-temperature dependence, not as a directly computed
Kronos anchor; a dedicated hardening-to-embrittlement calculation tied to the machine's own microstructure would replace
the estimate with an anchor. The confirming retirement tests, synthesized coupons, tensile and Charpy measurement, and
post-irradiation examination, are separate from this computational qualification.

## Contents of this package
```
KFE-056_README.md             this file
KFE-056_CITATION.cff          machine-readable citation
KFE-056_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-056_RELATED.md            human-readable interlink index
KFE-056_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-056_REPRODUCE.md          environment + step-by-step re-run
KFE-056_DATA_DICTIONARY.md    field definitions for every data file
KFE-056_NOTICE.md             copyright + rights + no-competing-interests
KFE-056_LICENSE               Apache-2.0 (code / scripts)
KFE-056_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-056_CONTACT.md            public contact -> /contact
KFE-056_MANIFEST.txt          file list (generated)
KFE-056_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-056_public_anchors.json
data/     KFE-056_canonical_anchors.csv - KFE-056_thermal.csv - KFE-056_swelling.csv - KFE-056_dbtt.csv - KFE-056_gates.csv/.json
figures/  KFE-056_fig1_thermal.{png,svg} - KFE-056_fig2_swelling.{png,svg} - KFE-056_fig3_dbtt.{png,svg} - KFE-056_figures_index.csv
scripts/  KFE-056_make_figures.py - KFE-056_verify_canon.py - KFE-056_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-056_make_figures.py        # regenerate all three figures from data/
python3 KFE-056_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and economics is reported
separately and is not part of this deposit. The first-principles and transport workload ran on a GPU
high-performance-computing campaign, with the reduced-order and analytic layers cross-checked on an in-house
verification node; no hardware model or vendor is named, and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

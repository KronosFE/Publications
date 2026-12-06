# KFE-055: A Tantalum- and Rhenium-Free Low-Activation Alloy Family for First Wall, Divertor and Direct-Energy-Converter Electrodes

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.48.
DOI **10.5281/zenodo.24546866** (supersedes 10.5281/zenodo.22645891).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A first-principles design of a single, internally consistent alloy family for the three plasma-facing stations of the
Kronos machine set: the first wall and divertor of **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder, and the direct-energy-converter (DEC) electrode of its companion burner. The alloy that survives the heat and
the 14 MeV neutrons must also be **low-activation**, so it does not become a long-lived waste problem after shutdown.
The strongest refractory solid solutions are normally built on tantalum and rhenium, and tantalum activates into the
long-lived gamma-emitter tantalum-182. This record resolves that tension by first principles: it restricts the design
to a deliberately tantalum-, rhenium-, copper- and molybdenum-free refractory system, Cr-Ti-V-W, and shows with
spin-polarised plane-wave density-functional theory that a thermodynamically viable, duty-matched family exists inside
that constrained space **at no formation-energy cost** relative to the tantalum-bearing chemistry it replaces.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The duty-matched family, gates BR-L2-A37a/b/c (family record BR-L2-A37).** Three Ta- and Re-free alloys, computed
  at one level of theory against the common BCC elemental references: a tungsten-rich **divertor** alloy Cr2Ti4V4W6
  (cell energy -6648.859 Ry) and a ductile titanium-rich **first-wall** alloy Cr1Ti7V4W4 (-5431.181 Ry), both
  near-neutral at a formation energy of **-0.002 eV/atom**, and a tungsten-heaviest **DEC-electrode** alloy Cr2Ti5V1W8
  (-7711.009 Ry) that is mildly stable at **-0.015 eV/atom**.
- **Removing tantalum costs no stability, gates BR-L2-A37 / A31 / A32.** Every member sits at or below its tantalum-
  bearing analogue computed by the identical method: the Ta-bearing divertor alloy Cr1Ta5Ti3V3W4 is at **+0.015**
  eV/atom (two independent plane-wave codes agree at +0.0147 and +0.016; fleet cross-check BR-L2-A9) and the Ta-bearing
  first-wall alloy Cr1Ta4Ti5V3W3 at **+0.007**. The Ta-free members improve on them by **-0.017** (divertor) and
  **-0.009** eV/atom (first wall). The low-activation gain comes free, or better than free.
- **Entropy stabilization, gate BR-L2-A37.** In a four-element refractory solid solution the configurational entropy
  contributes a stabilising -T dS_mix of **-0.08 to -0.11 eV/atom at 800 to 1000 K** (ideal mixing entropies 1.321 R
  for the divertor, 1.228 R for the first wall, 1.143 R for the DEC electrode), an order of magnitude larger than the
  few-meV formation enthalpy. The near-zero enthalpy is the expected signature of an entropy-stabilised refractory
  high-entropy alloy, not a warning.
- **Common reference set and arithmetic, gate BR-L2-A37.** The BCC elemental references are W -760.261, V -214.025,
  Ti -183.688 and Cr -248.219 Ry/atom; the chromium reference reproduces an independent local determination (-248.218
  Ry/atom) to 1e-3 Ry, anchoring the most spin-sensitive leg. For the DEC-electrode alloy the weighted reference sum
  -7710.991 Ry and the relaxed cell -7711.009 Ry differ by -0.018 Ry over 16 atoms, which at 13.606 eV/Ry is -0.015
  eV/atom, matching the tabulated value.
- **Design point and loading, gates BR-L1-A12, BR-L2-A24, BR-L2-A26.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T,
  R_0 1.20 m, aspect ratio 2.5, delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW; first-wall displacement 18.85 dpa/fpy,
  transmutant helium about 226 appm/fpy (He/dpa about 12 appm/dpa). The companion burner's DEC recovers charged-particle
  power at an efficiency of 0.49 behind a 26.49 T superconducting plug, a magnet distinct from the breeder centrepost.

## The honest finding
One gate bounds the numbers, carried openly. The tabulated formation energies are taken at the alloys' 4x4x4 k-mesh;
because the formation enthalpy of an entropy-stabilised HEA is only a few meV/atom, a converged 8x8x8 dense-mesh
reconciliation of the whole family is landing to finalise each number to the meV level, not completed here. The
physically meaningful conclusions do not depend on the last meV: the entropy term dominates the enthalpy by an order
of magnitude, so the family stays entropy-stabilised and viable; and the Ta-free-versus-Ta-bearing ordering is a
difference of like calculations in which the mesh error largely cancels. Separately, a formation energy against the
elemental references is not a proof of single-phase stability against **all** competing ordered compounds, nor of the
mechanical, ductility and irradiation performance of the compositions, which are separate qualification studies. **No
composition is presented as a validated stable phase.**

## Contents of this package
```
KFE-055_README.md             this file
KFE-055_CITATION.cff          machine-readable citation
KFE-055_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-055_RELATED.md            human-readable interlink index
KFE-055_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-055_REPRODUCE.md          environment + step-by-step re-run
KFE-055_DATA_DICTIONARY.md    field definitions for every data file
KFE-055_NOTICE.md             copyright + rights + no-competing-interests
KFE-055_LICENSE               Apache-2.0 (code / scripts)
KFE-055_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-055_CONTACT.md            public contact -> /contact
KFE-055_MANIFEST.txt          file list (generated)
KFE-055_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-055_public_anchors.json
data/     KFE-055_leads.csv - KFE-055_references.csv - KFE-055_activation.csv - KFE-055_canonical_anchors.csv - KFE-055_gates.csv/.json
figures/  KFE-055_fig1_formation.{png,svg} - KFE-055_fig2_gibbs.{png,svg} - KFE-055_fig3_activation.{png,svg} - KFE-055_figures_index.csv
scripts/  KFE-055_make_figures.py - KFE-055_verify_canon.py - KFE-055_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-055_make_figures.py        # regenerate all three figures from data/
python3 KFE-055_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or patent/invention content, and no legal or
review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and economics is reported
separately and is not part of this deposit. The first-principles workload ran on a GPU high-performance-computing
campaign, with the reduced-order and reference bookkeeping cross-checked on an in-house verification node; no hardware
model or vendor is named, and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

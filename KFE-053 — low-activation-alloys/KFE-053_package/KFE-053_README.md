# KFE-053: First-Principles Near-Neutral Low-Activation Refractory Alloys for Fusion Plasma-Facing Components

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.46.
DOI **10.5281/zenodo.24546862** (supersedes 10.5281/zenodo.22645744).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A first-principles screen of refractory multi-principal-element alloys for the structural and plasma-facing roles of
**Hyperion**, the compact negative-triangularity spherical-tokamak breeder, and the direct-energy-converter electrode
of its companion burner. A deuterium-tritium plasma exposes the first wall and plasma-facing components to a 14 MeV
neutron spectrum: at the Hyperion first wall the displacement rate is **18.85 dpa per full-power year** and transmutant
helium accumulates at about **226 appm per full-power year**. A system whose waste is to clear within a human lifetime
must be built, wherever the neutron flux is significant, out of low-activation elements combined so that no long-lived
activation product accumulates. This record reports a machine-learning-screened, DFT-confirmed, activation-filtered
pipeline that returns a family of **near-neutral** low-activation refractory alloys, shows that configurational entropy
carries them to a negative mixing free energy at service temperature, and places them inside the single-BCC
solid-solution window.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The near-neutral family, gates BR-L2-A9/A31/A34/A35/A37.** DFT formation energies against BCC elemental
  references: equiatomic refractory HEA W1Ta1V1Ti1 **+0.003**, first wall Cr1Ta4Ti5V3W3 **+0.007**, divertor
  Cr1Ta5Ti3V3W4 **+0.015** (two independent plane-wave codes agree, **+0.0147** and **+0.016**), blanket
  Cr3Ta3Ti3V3W4 **+0.021 eV/atom**; the tantalum- and rhenium-free sub-family spans **-0.002 to -0.015**. The family
  spans **-0.015 to +0.021 eV/atom**, and the result refutes an earlier spurious **-0.172 eV/atom** screen value.
- **Entropy stabilization, gate BR-L2-A9.** Once the ideal configurational mixing entropy is included every lead has
  a negative Gibbs mixing free energy of about **-0.11 to -0.12 eV/atom at 1000 K**; for an equiatomic four-component
  alloy the entropy term is **-0.120 eV/atom** (configurational entropy 1.386 R). These are entropy-stabilized
  single-BCC candidates, enthalpically metastable-to-marginal rather than deeply stable single phases.
- **Single-BCC consistency, gate BR-L2-A9.** Valence-electron concentrations of the leads span **4.88 to 5.31**, all
  below the **6.87** BCC-to-FCC boundary.
- **The screen, gate KX-L1-A4.** A CHGNet machine-learned-interatomic-potential screen of a **7500**-composition space
  returns eight leads; the MLIP proxy over-binds by 0.1 to 0.3 eV/atom and is used for ranking only, with every lead
  confirmed by DFT. SQS decorations use the frozen seed **20260726**.
- **Activation, gate BR-L2-A37.** The entropy-stabilized HEA family, built only from activation-benign elements,
  follows a clearance ladder: intermediate-level waste at one year, low-level waste at ten years, clearable at one
  hundred years, with a **long-lived fraction of zero**. A niobium- or zirconium-bearing reference retains a long-lived
  floor and stays intermediate-level.
- **Design point and loading, gates BR-L1-A12, BR-L2-A24, BR-L2-A26.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T,
  R_0 1.20 m, aspect ratio 2.5, delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW; first-wall displacement 18.85 dpa/fpy,
  transmutant helium about 226 appm/fpy (He/dpa about 12 appm/dpa).

## The honest findings
Two gates are carried openly. This is an internal-platform materials screen, not a qualified alloy. First, the
formation energies are a **0 K thermodynamic screen on a coarse 16-atom SQS cell**; a dense 8x8x8 refinement is
required to confirm the near-neutral ordering to the last digit and is carried openly as a second wave, not completed
here. Second, formation energy against the elemental references does not by itself establish single-phase stability
against **all** competing ordered compounds (the references are the elements, not a full convex hull with binaries),
nor does it establish the mechanical properties, ductility, or irradiation tolerance of the leads, which are separate
qualification studies. **No composition is presented as a validated stable phase**; the leads are DFT-confirmed
near-neutral compositional targets for an entropy-stabilized single BCC solid solution. Near-neutrality is the expected
thermodynamic signature of a genuine high-entropy solid solution, not a weakness: a deeply negative formation energy
would signal an ordering tendency and a competing intermetallic, precisely the precipitation the design must avoid.

## Contents of this package
```
KFE-053_README.md             this file
KFE-053_CITATION.cff          machine-readable citation
KFE-053_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-053_RELATED.md            human-readable interlink index
KFE-053_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-053_REPRODUCE.md          environment + step-by-step re-run
KFE-053_DATA_DICTIONARY.md    field definitions for every data file
KFE-053_NOTICE.md             copyright + rights + no-competing-interests
KFE-053_LICENSE               Apache-2.0 (code / scripts)
KFE-053_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-053_CONTACT.md            public contact -> /contact
KFE-053_MANIFEST.txt          file list (generated)
KFE-053_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-053_public_anchors.json
data/     KFE-053_canonical_anchors.csv - KFE-053_leads.csv - KFE-053_activation.csv - KFE-053_gates.csv/.json
figures/  KFE-053_fig1_formation.{png,svg} - KFE-053_fig2_gibbs.{png,svg} - KFE-053_fig3_activation.{png,svg} - KFE-053_figures_index.csv
scripts/  KFE-053_make_figures.py - KFE-053_verify_canon.py - KFE-053_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-053_make_figures.py        # regenerate all three figures from data/
python3 KFE-053_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials
resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and economics is
reported separately and is not part of this deposit. The first-principles workload ran on a GPU
high-performance-computing campaign, with the reduced-order and analytic layers cross-checked on an in-house
verification node; no hardware model or vendor is named, and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

# KFE-108: Red-Teaming the Frozen Design Point

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.101.
DOI **10.5281/zenodo.24546954** (supersedes 10.5281/zenodo.22645720).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
An adversarial red-team of the binding engineering gates of the two Kronos machines: the compact
negative-triangularity spherical-tokamak breeder **Hyperion** and the separate deuterium-helium-3 tandem-mirror
**burner**. A design that publishes its negatives is honest; a design that then bounds whether each negative can be
closed is useful. The method is a min-max feasibility program: with the mission anchors held fixed, we seek the
admissible move that lifts the weakest normalised gate margin the furthest, and we bound each candidate with a
conservative reduced-order screening model whose pass is a sufficient condition for a high-fidelity pass. Four gates
bind, and each has a bounded, named closing path. Every headline is a reduced-order screening bound that directs
high-fidelity validation, not a banked result.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The four binding gates and their closing levers (public canon)
- **W1 current drive (breeder), gate BR-CX-07 / BR-L2-A19.** The solenoid-free baseline sustains flat-top with
  **118.5 MW** of neutral-beam current drive at a low bootstrap fraction **f_bs = 0.155**, which exceeds the fusion power
  **85.04 MW**: the honest negative. An advanced operating point inside the unused Troyon headroom lifts the bootstrap
  fraction toward **0.45** and raises the current-drive efficiency, dropping the burden to **50 MW** (a **58 percent**
  reduction, below fusion power) while the 14 MeV neutron source rises **1.68x**; the point uses **49 percent** of the
  Troyon ceiling and the external-kink margin stays at **1.15 to 1.31x**. The lever is unused pressure headroom, not new
  physics.
- **W2 tritium (breeder), gate BR-L1-A5 / BR-L2-A11h.** The literal frozen blanket recipe breeds net **TBR = 1.026**,
  marginal against the **1.05** self-sufficiency threshold and fragile against the beryllium-multiplier fraction.
  Stacking four multiplier-independent levers (outboard-blanket thickness, a sacrificial inboard liner, lithium-6
  enrichment, a reflector) restores closure to a sub-additive upper bound **TBR <= 1.204**, above the threshold and
  consistent with the blanket-thickness scan (**1.2407** at 65 cm) and the CAD centrepost scan (**1.0537**). The closure
  no longer depends on an unproven multiplier fraction; the honest statement is the bound, not a banked TBR.
- **W3 materials testing (breeder), gate BR-SX-02.** The device is a high-fluence volume source, not a high-rate point
  source. The wall-loading-anchored first-wall displacement rate is **18.85 dpa/fpy** (audited **19.66**); a
  reduced-standoff re-entrant test port reaches about **19.7 dpa/fpy** on the conservative n=1 geometric bound with no
  change to mission power. The competing lever, raising the plasma current, trades centrepost life and is reported as a
  conditional negative rather than promoted.
- **Burner plug density, gate AG-CX-02 / AG-CX-05 / AG-DR-03.** The entry gate is the plug-to-central density ratio
  **n_p/n_c = 16** set by the Boltzmann relation exp(e phi_i / T_e); this is a robust Pareto knee (the ion-confining
  potential saturates near **249 keV** by R about 16 while the gain Q_E rides a steep cliff only beyond it:
  1.32, 2.7, 23 at R = 16, 20, 24). A hot-electron thermal barrier acting inside the exponent (T_b/T_e about **2.2**)
  lowers the required ratio to about **3.5**, and a centrifugal rotating-mirror architecture replaces the electrostatic
  plug with a centrifugal potential and removes the density-ratio gate entirely (about **1.0**), at the cost of a new,
  unresolved reactor-scale rotational (interchange) stability question. A higher-field plug coil is ruled out: it does
  not reduce the phi_i requirement and only raises magnet stress.

## The frozen anchors (public canon)
- **Breeder (Hyperion):** Q **3.076**, P_fus **85.04 MW**, I_p **9.66 MA**, delta **-0.30**, kappa **2.0**, B_0 **8.0 T**,
  aspect ratio **2.5**, R_0 **1.20 m**, centrepost peak field **16.84 T**; baseline f_bs **0.155**, baseline poloidal
  beta **0.371**.
- **Burner (D-3He tandem mirror):** engineering gain Q_E **1.318**, neutron fraction **5.44 percent**, plug peak field
  **26.49 T**, direct-conversion efficiency **0.70** (design basis; 0.49 floor); burner fusion power 4298.5 MW, burner neutron power 233.95 MW. The
  breeder centrepost (16.84 T) and the burner plug (26.49 T) are two distinct magnets and are never conflated.

## The honest open gate
The one gate the analysis opens rather than closes is the **rotational (interchange) stability** of the centrifugal
alternative at reactor scale (gate AG-DR-03). Removing the electrostatic plug by supersonic rotation trades a known gate
for a new one: the central cell is interchange-unstable when unrotated, and while the central beta (0.55) sits a factor
1.82 below the hard beta = 1 limit, the velocity-shear and curvature balance that must stabilise a reactor-scale
supersonically rotating column is not resolved by a reduced-order model and is the subject the high-fidelity follow-on
must address. More generally, every headline here is a reduced-order screening bound; none is a banked result.

## Contents of this package
```
KFE-108_README.md             this file
KFE-108_CITATION.cff          machine-readable citation
KFE-108_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-108_RELATED.md            human-readable interlink index
KFE-108_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-108_REPRODUCE.md          environment + step-by-step re-run
KFE-108_DATA_DICTIONARY.md    field definitions for every data file
KFE-108_NOTICE.md             copyright + rights + no-competing-interests
KFE-108_LICENSE               Apache-2.0 (code / scripts)
KFE-108_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-108_CONTACT.md            public contact -> /contact
KFE-108_MANIFEST.txt          file list (generated)
KFE-108_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-108_public_anchors.json
data/     KFE-108_canonical_anchors.csv - KFE-108_margins.csv - KFE-108_w1_currentdrive.csv - KFE-108_tbr_stack.csv - KFE-108_plug_alt.csv - KFE-108_gates.csv/.json
figures/  KFE-108_fig1_margins.{png,svg} - KFE-108_fig2_w1.{png,svg} - KFE-108_fig3_tbr.{png,svg} - KFE-108_fig4_plug.{png,svg} - KFE-108_figures_index.csv
scripts/  KFE-108_make_figures.py - KFE-108_verify_canon.py - KFE-108_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-108_make_figures.py        # regenerate all four figures from data/
python3 KFE-108_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). Every headline is a conservative reduced-order screening bound and a ranked
alternative, not a banked high-fidelity result; each promoted path is a candidate for validation. The breeder is a
strategic 14 MeV neutron source and makes no net-electricity claim, and economics is reported separately and is not part
of this deposit. The high-fidelity anchors that verify the screening bounds ran on a GPU high-performance-computing
campaign, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**

# KFE-067: Tandem-Mirror End-Cell and Plug Alternatives for a D–³He Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.60.
DOI **10.5281/zenodo.24546881** (supersedes 10.5281/zenodo.22645939).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The end-cell down-select of **Aegis**, the D–³He tandem-mirror burner of the Kronos line (the same physics in a second
housing is the MetroVolt data-centre unit). The end cell of a tandem-mirror burner must do three things at once: keep
the plug plasma micro-stable, set the mirror ratio that trades engineering gain against axial end loss, and expand the
escaping flux tube onto a survivable end wall. Each of those jobs admits more than one physical solution, so this record
does not assume an answer; it down-selects each lever with a tested computation, around the frozen burner operating
point (engineering gain Q_E 1.318, neutron fraction 5.44 percent, direct-conversion fraction 0.49).

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Kinetic stabilizer, gate AG-CX-03.** A 1D3V electromagnetic hybrid particle-in-cell study shows an energetic 90 keV
  isotropic stabilizer drives the plug anisotropy-driven ion-cyclotron growth rate from **gamma/omega_ci 0.0365** at
  f_s 0 through 0.0239 and **0.0114** to full suppression by f_s 0.45, cutting the saturated field-energy amplification
  from **145x** to 50x, 23x and **3x**. The selected minimum stabilizer fraction is **f_s >= 0.30**, and the reduced
  marginal-stability estimate places the threshold at **f_s^crit 0.31** (beta_parallel 1.45), within one grid step of
  the kinetic onset.
- **Resonant mechanism, gates AG-CX-03, AG-CX-07.** The stabilising agent is the energetic, velocity-matched population,
  not density dilution: the 90 keV stabilizer sits at v_warm about **0.85** of the Alfven speed, resonant with the
  ion-cyclotron mode, while a cold 3 keV fill at about **0.16** v_A leaves the growth rate flat and is inert.
- **Mirror-ratio optimum, gate AG-CX-06.** Over R_mc **2.98 to 7.07** (on-axis mirror field 11 to 26 T) the engineering
  gain rises monotonically **Q_E 1.150 to 1.555** at a nearly constant marginal gain (dQ_E/dR_mc about **0.099**) against
  a near-linear expander-area penalty, so the burner is placed at the interior knee **R_mc 4.61 (B_m 17 T), Q_E 1.318**,
  the frozen burner gain, behind a **26.49 T** plug coil; the direct-conversion fraction holds at **0.49** across the
  scan.
- **Expander floor, gate AG-CX-11.** The end-wall heat flux obeys the exact inverse law q_end = (P_ax/A_thr)/Lambda;
  bringing the **2.72 GW** axial end-loss stream through a **0.752 m2** throat to the **2.5 MW/m2** survivable limit
  requires a flux expansion **Lambda 1447x** (1447.04 to four figures).
- **Two distinct magnets.** The burner plug coil (**26.49 T** peak conductor field, thermal margin 37 K, load fraction
  0.43) and the breeder centrepost (**16.84 T**) are different magnets in different machines; the burner on-axis mirror
  field at the knee is a third field, 17 T.

## The honest gate
One gate is carried openly, and it is dimensionality. The stabilizer growth rates are from a 1D3V electromagnetic hybrid
particle-in-cell model, which resolves the parallel-propagating anisotropy microstability channel but not the full
two-dimensional plug geometry, and in particular not the good-curvature MHD interchange and ballooning role a kinetic
stabilizer also plays. A **two-dimensional kinetic confirmation** of the suppression and of the MHD role is the single
open refinement; it strengthens an already monotonic and complete one-dimensional result rather than reopening it. The
absolute growth-rate magnitudes are model-dependent lower bounds (finite resistivity, coarse cell spacing, single seed),
while the relative f_s trend, computed with identical numerics across the four runs, is the robust deliverable.

## Contents of this package
```
KFE-067_README.md             this file
KFE-067_CITATION.cff          machine-readable citation
KFE-067_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-067_RELATED.md            human-readable interlink index
KFE-067_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-067_REPRODUCE.md          environment + step-by-step re-run
KFE-067_DATA_DICTIONARY.md    field definitions for every data file
KFE-067_NOTICE.md             copyright + rights + no-competing-interests
KFE-067_LICENSE               Apache-2.0 (code / scripts)
KFE-067_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-067_CONTACT.md            public contact -> /contact
KFE-067_MANIFEST.txt          file list (generated)
KFE-067_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-067_public_anchors.json
data/     KFE-067_stabilizer.csv · KFE-067_mirror_scan.csv · KFE-067_expander.csv · KFE-067_magnets.csv · KFE-067_levers.csv · KFE-067_canonical_anchors.csv · KFE-067_gates.csv/.json
figures/  KFE-067_fig1_stabilizer.{png,svg} · KFE-067_fig2_mirror.{png,svg} · KFE-067_fig3_expander.{png,svg} · KFE-067_figures_index.csv
scripts/  KFE-067_make_figures.py · KFE-067_verify_canon.py · KFE-067_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-067_make_figures.py        # regenerate all three figures from data/
python3 KFE-067_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials
resolve in the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and
MetroVolt) is the power machine and carries the engineering-gain story; the breeder (Hyperion) is a separate machine
with a fuel mission and makes no net-electricity claim. The two magnets that appear here, the burner plug coil and the
breeder centrepost, are kept explicitly distinct. Economics is reported separately and is not part of this deposit. The
particle-in-cell and reduced-order solves ran on a GPU high-performance-computing campaign; no hardware model or vendor
is named, and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

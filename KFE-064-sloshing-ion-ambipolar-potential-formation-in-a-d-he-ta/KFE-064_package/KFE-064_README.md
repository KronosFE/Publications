# KFE-064: Sloshing-Ion Ambipolar-Potential Formation in a D–³He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.57.
DOI **10.5281/zenodo.24546875** (supersedes 10.5281/zenodo.22645913).
Authors: P. I. Ford, R. J. Weggel, C. F. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The plug physics of **Aegis**, the D–³He tandem-mirror burner of the Kronos line (the same physics in a second
housing is the MetroVolt data-centre unit). The engineering gain of a tandem-mirror burner is set, through an
exponential Pastukhov confinement law, by the ambipolar potential its high-field end plug can hold. This record resolves
the plug as a coupled electrostatic-kinetic problem and settles its four load-bearing questions together: whether the
potential forms in the confining shape, where on the density-ratio trade the machine should sit, whether the plug is
microstable there, and what distribution leaves the plug and feeds the direct converter.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Sloshing potential formation, anchor AG-CX-01.** A **50-degree** sloshing-ion load forms twin, off-midplane
  potential peaks at **z/L_m = 0.24** (exactly the turning point csc-squared of 50 degrees = **1.70**) with an ambipolar
  well depth **0.38 T_i** between them: a confining double-hump, not a non-confining midplane spike.
- **Density-ratio–potential Pareto, anchor AG-CX-02.** The plug potential saturates by the canonical density ratio
  **R = 16** at **248.7 keV** (e phi_i/T_i **2.76**, the Boltzmann target ln 16 = **2.773**), with the operating
  electron temperature **T_e = 89.7 keV** pinned by synchrotron loss. The engineering gain rides a cliff beyond the
  knee, **Q_E = 1.318, 2.73, 23.5** over R = 16, 20, 24, so the local gain sensitivity d ln Q_E / d ln R is a modest
  **1.1** at the knee and climbs past **8** past R = 20; the design banks the robust knee with margin down to R = 14.
- **End-cell DCLC suppression, anchor AG-CX-03.** A WarpX one-dimensional hybrid simulation (90 keV, 10 T, anisotropy 2)
  quenches the drift-cyclotron-loss-cone mode monotonically: the normalised growth rate falls
  **gamma/omega_ci = 0.037, 0.024, 0.011** at f_s = 0, 0.15, 0.30, with no clean exponential growth by **f_s = 0.45**,
  and the saturated fluctuation amplitude falls from about **145x** to about **3x** the noise floor. A stabilizer
  fraction of **0.30 to 0.45** closes the channel.
- **Non-Maxwellian tail, anchor AG-CX-04.** The plug distribution is strongly non-Maxwellian, carrying a supra-thermal
  shoulder above **E = 4 T_i** that dominates the D–³He reactivity and feeds the direct converter at
  **eta = 0.49**, so injection energy is a shared control over reactivity and the converter spectrum.
- **Dimensionless regime, anchor KX-L1-A2.** e phi_i/T_i **2.76**, e phi_e/T_e **6.14**, magnetisation a/rho_i
  **143.9**, all an order of magnitude above the Pastukhov validity floor e phi/T **0.5**.
- **Reference operating point, gate BU-L1-A1.** The burner operating point this plug study sits on: engineering gain
  **Q_E 1.318**, neutron fraction **5.44%**, plug-coil peak field **26.49 T**, D–³He proton branch
  **14.68 MeV**, direct-converter efficiency **0.70** (design basis; 0.49 floor).

## The honest gate
One gate is carried openly. The potential-formation, stabilizer and tail results are reduced-kinetic and
one-dimensional hybrid models that establish the mechanisms and the operating window; they do not resolve the fully
three-dimensional, self-consistent coupling of the sloshing orbits, the ambipolar potential, and the DCLC/AIC spectrum
in a finite-length high-field plug. A three-dimensional kinetic (full particle-in-cell) confirmation of the coupled
plug, built to the same 90 keV, anisotropy-2 parameters and the canonical R = 16, is the natural next step. The
engineering-gain closure inherits the synchrotron and recirculation assumptions of the companion power-balance papers,
and the residual Alfven-ion-cyclotron branch after the warm-fill is a plug-gate caveat carried in the companion
microstability study, not a showstopper.

## Contents of this package
```
KFE-064_README.md             this file
KFE-064_CITATION.cff          machine-readable citation
KFE-064_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-064_RELATED.md            human-readable interlink index
KFE-064_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-064_REPRODUCE.md          environment + step-by-step re-run
KFE-064_DATA_DICTIONARY.md    field definitions for every data file
KFE-064_NOTICE.md             copyright + rights + no-competing-interests
KFE-064_LICENSE               Apache-2.0 (code / scripts)
KFE-064_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-064_CONTACT.md            public contact -> /contact
KFE-064_MANIFEST.txt          file list (generated)
KFE-064_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-064_public_anchors.json
data/     KFE-064_canonical_anchors.csv · KFE-064_pareto.csv · KFE-064_stabilizer.csv · KFE-064_potential_profile.csv · KFE-064_tail.csv · KFE-064_turning_point.csv · KFE-064_gates.csv/.json
figures/  KFE-064_fig1_potential.{png,svg} · KFE-064_fig2_pareto.{png,svg} · KFE-064_fig3_stabilizer.{png,svg} · KFE-064_figures_index.csv
scripts/  KFE-064_make_figures.py · KFE-064_verify_canon.py · KFE-064_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-064_make_figures.py        # regenerate all three figures from data/
python3 KFE-064_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and MetroVolt) is
the power machine and carries the net-electric story; the breeder (Hyperion) is a separate machine with a fuel mission
and makes no net-electricity claim. The plug field is held distinct throughout from the breeder centrepost. Economics is
reported separately and is not part of this deposit. The orbit, sweep, particle-in-cell and Fokker-Planck solves ran on
a GPU high-performance-computing campaign; no hardware model or vendor is named, and no compute-cost information is part
of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

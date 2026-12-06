# KFE-063: ECH-Sustained Thermal-Barrier Decoupling in the D–³He Tandem-Mirror Plug

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.56.
DOI **10.5281/zenodo.24546874** (supersedes 10.5281/zenodo.22645781).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The plug mechanism of **Aegis**, the D–³He tandem-mirror burner of the Kronos line (the same physics in a second
housing is the MetroVolt data-centre unit). The recirculating power of a tandem-mirror burner is set almost entirely by
the electrostatic potential the end plugs raise to confine the central-cell ions. When the plug and central-cell
electrons are Boltzmann-connected, holding that potential chains it to the central-cell electron temperature and costs a
frozen 1092.5 MW of central-cell electron-cyclotron heating. This record formalises the **thermal barrier** that breaks
the coupling: a local density and potential depression, sustained jointly by ECH hot electrons and a sloshing-ion
population, thermally isolates the plug electrons so the confining potential is set by a hot plug electron temperature
and a density ratio instead.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Thermal-barrier decoupling, gate KX-L1-A13-BU.** Booking the barrier, the ion-confining potential requirement falls
  from **248.75 keV** (barrier-less) to **167.9 keV** (thermal barrier), a **33 percent** cut in the binding gate. The
  reduction is dominated by making the ion temperature the lever, which supplies about **111 keV** of the buying power,
  against **14 keV** or less for every other lever (hot-electron temperature, density ratio, mirror ratio, sloshing
  angle) individually.
- **Recirculating-power removal, gate KX-L1-A13-BU.** Decoupling the plug electrons removes the **1092.5 MW** of
  central-cell electron-cyclotron heating from the recirculating budget, lifting the engineering gain from the
  design-point **Q_E 1.318** toward **3 to 5** in the fully realised limit.
- **Reference power balance, gate BU-L1-A1.** The frozen design point: fusion power **4298.5 MW**, neutron power
  **233.95 MW** (f_n **5.44%**), normalised potential e phi_i/T_i **2.764** at T_i about 90 keV and central-cell
  electron temperature T_e **89.72 keV**, mirror ratio **4.61**, loss-cone half-angle **27.77 deg**, plugged confinement
  time tau_p **3.73 s**, effective charge Z_eff **1.462**, bremsstrahlung / synchrotron **743.10 / 1803.04 MW**,
  direct-conversion efficiency eta_DEC **0.49**, plug-coil peak field **26.49 T**.
- **Decoupling condition, gate KX-L1-A13-BU.** The two electron populations decouple once the barrier depth satisfies
  **e phi_b/T_e >= ln(n_c/n_b)**; the depth grows only logarithmically with the density ratio, so a representative
  depression n_c/n_b of about 3 needs only e phi_b/T_e of about 1.1.
- **Pastukhov closure, gate BU-L1-A1.** The ion confinement rises exponentially in the normalised potential,
  n tau_p ~ u e^u; at the operating point u 2.764 the enhancement u e^u is about 43.8 and tau_p is 3.73 s.
- **Carried microstability, gates BU-L2-A5, BU-L2-A7.** The warm-fill knee that marginally stabilises the
  drift-cyclotron-loss-cone branch is f **6.25%** (=1/16; reduced dispersion at **5.9%**), with a residual
  Alfven-ion-cyclotron branch at gamma/omega_ci about **0.037** across f 0 to 10 percent.
- **Retire-ability, gate KX-L1-A13-BU.** Scored on design-preservation, test-platform maturity and residual gap, the
  mechanism ranks first among the burner's plug alternatives, with a closeness-to-buildable-closure of **0.83** at a
  technology readiness of order four.

## The honest gate
The 33 percent potential cut and the 1092.5 MW ECH deletion are self-consistent reduced-order and reduced-kinetic
results at the design point. The aggressive engineering-gain range of **3 to 5** assumes a **fully realised** barrier,
that is, complete decoupling of the plug and central-cell electrons at the modelled hot-electron temperature and density
ratio. That assumption, the barrier's ECH coupling efficiency, and the collisional filling rate are what a WHAM-scale
barrier demonstration must confirm; the carried microstability is a plug-gate caveat, not a showstopper. The barrier
lowers the binding gate; it does not by itself close the machine, and no achieved **Q_E above 1.318** is claimed.

## Contents of this package
```
KFE-063_README.md             this file
KFE-063_CITATION.cff          machine-readable citation
KFE-063_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-063_RELATED.md            human-readable interlink index
KFE-063_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-063_REPRODUCE.md          environment + step-by-step re-run
KFE-063_DATA_DICTIONARY.md    field definitions for every data file
KFE-063_NOTICE.md             copyright + rights + no-competing-interests
KFE-063_LICENSE               Apache-2.0 (code / scripts)
KFE-063_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-063_CONTACT.md            public contact -> /contact
KFE-063_MANIFEST.txt          file list (generated)
KFE-063_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-063_public_anchors.json
data/     KFE-063_canonical_anchors.csv · KFE-063_potential_cut.csv · KFE-063_levers.csv · KFE-063_pastukhov.csv · KFE-063_barrier_depth.csv · KFE-063_power_channels.csv · KFE-063_qe_uplift.csv · KFE-063_benchmark.csv · KFE-063_gates.csv/.json
figures/  KFE-063_fig1_gatecut.{png,svg} · KFE-063_fig2_pastukhov.{png,svg} · KFE-063_fig3_barrier.{png,svg} · KFE-063_figures_index.csv
scripts/  KFE-063_make_figures.py · KFE-063_verify_canon.py · KFE-063_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-063_make_figures.py        # regenerate all three figures from data/
python3 KFE-063_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and MetroVolt)
and the breeder (Hyperion) are named by what they do, and neither is presented here as a net-power plant. Economics is
reported separately and is not part of this deposit. The kinetic solves ran on a GPU high-performance-computing
campaign; no hardware model or vendor is named, and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

# KFE-060: RF Alpha-Channeling in a D–³He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.53.
DOI **10.5281/zenodo.24546871** (supersedes 10.5281/zenodo.22645712).
Authors: P. I. Ford and G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A kinetic study of **RF alpha-channeling** in the D–³He tandem-mirror burner of the Kronos line (**Aegis** in its
forward-base housing, MetroVolt in its data-centre housing). Almost all of the energy from the D–³He reaction is born as
fast, mirror-trapped charged particles, and how those products are disposed of sets the recirculating power that gates
the engineering gain. Alpha-channeling is a resonant wave that removes energy from a fusion product, hands it to the
fuel ions, and diffuses the spent ash toward the loss boundary through the same interaction. This record formalises the
mechanism as a bounce-averaged Fokker-Planck problem closed by a quasilinear cyclotron-resonant operator, derives the
Fisch-Rax energy-position coupling that makes channeling a **bounded** lever, and evaluates it at the frozen M-45 burner
operating point.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The bounded lever, gate BU-L2-A8.** RF alpha-channeling raises the recoverable charged fraction F_rec from a
  collisional baseline near **8 percent** to about **80 percent** at the frozen burner point, a factor-of-ten lever on
  the reduced bounce-averaged Fokker-Planck solve.
- **The channeled recovery, gate BU-L2-A8.** Channeling recovers up to **195 MW** into the confined fuel ions (**86 MW**
  at the conservative spectral parameter kappa = 4), against a plug-localised warm-fill RF cost of **40 to 110 MW** at
  full balance (**16 to 47 MW** injection only). A full-volume warm fill of about **3700 MW** (about 85 percent of
  P_fus) is energetically precluded.
- **The classical split, gate BU-L2-A8.** The critical energy **E_c 3.68 MeV** sits essentially at the alpha birth
  energy, giving a classical ion-heating fraction **F_i 0.748**; the usefully recoverable confined share is far smaller
  without channeling.
- **The resonance, gate SC-BU-2.** The deuterium cyclotron fundamental at the throat field 17 T is **f_ci 128.7 MHz**;
  the loss-cone half-angle is **27.77 deg** at effective mirror ratio **4.61**.
- **The warm fill, gates BU-L2-A5, BU-L2-A7.** The scheme coexists with a **6.25 percent** warm fill at T_eff about
  **57 keV** that stabilises the DCLC mode, and the residual AIC branch is flat at **gamma/Omega_ci about 0.037**.
- **The frozen operating point, gate BU-L1-A1.** Q_E **1.318**, P_fus **4298.5 MW**, D–³He channel **3868.0 MW**,
  neutron fraction **5.44 percent** (**233.95 MW**), plug potential **248.75 keV**: an input to this study, untouched by
  channeling.
- **Solver verification, gate KX-L1-A6.** The finite-volume velocity-diffusion discretisation is verified by the method
  of manufactured solutions, with an observed order of accuracy **1.98**.

## The honest gate
One gate is carried openly. The 80 percent recoverable fraction and the 195 MW recovery are outputs of a **reduced**
kinetic model: a two-dimensional (v, xi) bounce-averaged Fokker-Planck solve with a quasilinear RF operator,
zero-dimensional in configuration space, with an idealised wave field and **no** full ICRF ray tracing, mode-conversion
physics, or resonance-overlap accessibility (these are GENRAY cross-checks, not resolved self-consistently). The
warm-fill loss cone is magnetic-only, and the result is self-consistent **only under plug localisation**: the ledger
closes when the warm fill and channeling wave are confined to about 1 to 3 percent of the central-cell volume, and it
does not close for a full-volume fill, whose about 3.7 GW RF cost is precluded. Kronos has built no channeling antenna;
this is a modelled lever, and the closing engineering step is a launcher and coupling design and a full wave-field
solve. The lever does not change the plug-gated closure: the engineering gain **Q_E 1.318** is untouched.

## Contents of this package
```
KFE-060_README.md             this file
KFE-060_CITATION.cff          machine-readable citation
KFE-060_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-060_RELATED.md            human-readable interlink index
KFE-060_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-060_REPRODUCE.md          environment + step-by-step re-run
KFE-060_DATA_DICTIONARY.md    field definitions for every data file
KFE-060_NOTICE.md             copyright + rights + no-competing-interests
KFE-060_LICENSE               Apache-2.0 (code / scripts)
KFE-060_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-060_CONTACT.md            public contact -> /contact
KFE-060_MANIFEST.txt          file list (generated)
KFE-060_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-060_public_anchors.json
data/     KFE-060_canonical_anchors.csv · KFE-060_recoverable.csv · KFE-060_rf_ledger.csv · KFE-060_power_branches.csv · KFE-060_mms.csv · KFE-060_resonance.csv · KFE-060_gates.csv/.json
figures/  KFE-060_fig1_recoverable.{png,svg} · KFE-060_fig2_rf_ledger.{png,svg} · KFE-060_fig3_mms.{png,svg} · KFE-060_figures_index.csv
scripts/  KFE-060_make_figures.py · KFE-060_verify_canon.py · KFE-060_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-060_make_figures.py        # regenerate all three figures from data/
python3 KFE-060_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and MetroVolt)
is the power machine and carries the net-electric story; the breeder (Hyperion) is a separate machine with a fuel
mission and makes no net-electricity claim. The engineering gain is set by the plug gate and is not changed by
channeling. Economics is reported separately and is not part of this deposit. The kinetic solves ran on a GPU
high-performance-computing campaign; no hardware model or vendor is named, and no compute-cost information is part of
this record.

Contact: **https://www.kronosfusionenergy.com/contact**

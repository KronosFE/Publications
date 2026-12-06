# KFE-083: A Real-Time Control Suite for a D-3He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.76.
DOI **10.5281/zenodo.24546911** (supersedes 10.5281/zenodo.22645811).
Authors: P. I. Ford and G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The **control suite** for the Kronos D-3He tandem-mirror burner, the platform behind the Aegis forward-base and
MetroVolt data-centre products. A tandem mirror confines its central cell not with a closed magnetic surface but with an
electrostatic dam: two high-field end plugs build an ambipolar potential, and the burner's electric gain lives or dies on
whether that plug is held on, not past, its velocity-space microstability margin. This record states sixteen closed-loop
controllers, spanning plug potential, sloshing-ion and ambipolar-hole shaping, DCLC/AIC microstability, RF
alpha-channeling, central-cell density and mirror-ratio regulation, direct-energy-conversion dispatch, and
millisecond-class electronic load-following. Each controller is a receding-horizon model-predictive controller confined
to a forward-invariant safe set by a control-barrier projection, and each setpoint is bound to a reproduced anchor in the
Kronos Physics De-Risking Register.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Direct-conversion dispatch, gate BU-L1-A10.** The direct converter dispatches at the design-basis efficiency **eta_DEC = 0.70** (0.49 is the conservative floor) to close an electric gain **Q_E = 1.318**; break-even **Q_E = 1** is reached if the converter efficiency degrades to **eta_DEC = 0.53** (= 0.70/1.318). Only **f_n = 5.44%** of the fusion power emerges as neutrons.
- **DCLC/AIC microstability, gates BU-L2-A5, BU-L2-A7 (AG-CX-07).** The drift-cyclotron loss-cone mode is marginal
  (gamma = 0) at a warm-fill fraction **f_w* = 5.9%**, essentially at the **6.25%** design target set by the inverse
  plug/cell density ratio 1/16. A particle-in-cell audit shows the anisotropy-driven Alfven ion-cyclotron branch persists
  at **gamma/omega_ci ~ 0.037**, flat across the fill range, and is the suite's one open plug gate.
- **RF alpha-channeling, gate BU-L2-A8.** A reduced Fokker-Planck plus ICRF analysis returns up to **195 MW** of
  fusion-product power to the ions for a plug-localised antenna power of **40 to 110 MW** at an effective plug temperature
  of about **57 keV**; the deuterium ion-cyclotron frequency is **129.6 MHz**.
- **Plug and geometry, gates SC-BU-1, SC-BU-2.** The ambipolar confining potential follows e*phi_c/T_e = ln(n_plug/n_cell)
  = ln(16) ~ **2.77** at the **16x** density ratio; the single-cell mirror ratio is **R_m = 4.607**, giving a loss-cone
  half-angle **theta_lc = 27.77 deg**; the plug-coil peak field is **26.49 T**.
- **Robustness, gate KX-L1-A5-BU.** A **40,000**-sample global Monte-Carlo places the operating point at
  **Q_E = 1.317 +/- 0.14** with **P(Q_E > 1) = 1.0**, the central-cell beta dominating (rank correlation **0.93**).
- **Safe-set audit, gate CBF-AUDIT.** An adversarial audit of the control-barrier projection intercepted **3000 of 3000**
  deliberately unsafe candidate actions with zero escapes over **150,000** closed-loop steps; the load-following throttle
  band is bounded by the **4.14x** recirculation leverage.

## The honest gate
The warm-fill that stabilises the DCLC loss-cone mode does **not** quench the anisotropy-driven AIC branch, which sits at
gamma/omega_ci ~ 0.037, flat across f_w 0 to 10%. This residual AIC activity is the suite's one open plug gate: a real
control caveat, not a showstopper, owned by the sloshing-ion (BU-003) and sloshing-angle (BU-018) controllers that shape
the plug's perpendicular anisotropy, with closure registered as a follow-on. Separately, the closed-loop controller
results are pre-registered targets built to the reproduced physics anchors; the anchors are frozen and independently
re-run, but hardware-in-the-loop confirmation of the controllers is the gate to full runtime authority.

## Contents of this package
```
KFE-083_README.md             this file
KFE-083_CITATION.cff          machine-readable citation
KFE-083_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-083_RELATED.md            human-readable interlink index
KFE-083_PROVENANCE.md         codes, canon anchors, firewall, v1->v2 changelog
KFE-083_REPRODUCE.md          environment + step-by-step re-run
KFE-083_DATA_DICTIONARY.md    field definitions for every data file
KFE-083_NOTICE.md             copyright + rights + no-competing-interests
KFE-083_LICENSE               Apache-2.0 (code / scripts)
KFE-083_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-083_CONTACT.md            public contact -> /contact
KFE-083_MANIFEST.txt          file list (generated)
KFE-083_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-083_public_anchors.json
data/     KFE-083_canonical_anchors.csv · KFE-083_suite.csv · KFE-083_microstability.csv · KFE-083_dec_dispatch.csv · KFE-083_alpha_channeling.csv · KFE-083_uq_qe.csv · KFE-083_uq_drivers.csv · KFE-083_latency.csv · KFE-083_gates.csv/.json
figures/  KFE-083_fig1_microstability.{png,svg} · KFE-083_fig2_dec_dispatch.{png,svg} · KFE-083_fig3_robustness.{png,svg} · KFE-083_figures_index.csv
scripts/  KFE-083_make_figures.py · KFE-083_verify_canon.py · KFE-083_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-083_make_figures.py        # regenerate all three figures from data/
python3 KFE-083_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The burner is named by function; its electric gain Q_E = 1.318 is the
frozen recirculation-resolved operating point of the direct converter, not a grid-scale net-power claim, and economics is
reported separately and is not part of this deposit. The anchoring physics ran on a GPU high-performance-computing
campaign, with the reduced-order and analytic layers on an in-house node; no hardware model or vendor is named, and no
compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

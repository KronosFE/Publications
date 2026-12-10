# KFE-061: Velocity-Space Microstability at the DCLC Knee

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.54.
DOI **10.5281/zenodo.24546872** (supersedes 10.5281/zenodo.22645714).
Authors: P. I. Ford and G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The plug microstability gate of **Aegis**, the D–³He tandem-mirror burner of the Kronos line. A tandem mirror confines
the central-cell ions behind a large positive ambipolar potential raised by a high-field end plug. The loss-cone ion
distribution that builds that potential is also the free-energy source for the drift-cyclotron loss-cone (DCLC)
instability, the mode that limited mirror-plug performance historically. This record resolves, quantitatively, whether
the Kronos plug is DCLC-stable at its frozen operating point, and it quantifies the residual anisotropy-driven
Alfven-ion-cyclotron (AIC) branch that a warm fill does not remove. The flute-limit electrostatic DCLC dispersion and
the parallel electromagnetic AIC dispersion are mapped with a grid-based kinetic dispersion solver and cross-checked
against electromagnetic particle-in-cell.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Frozen plug operating point, anchors BU-L2-A5/A7.** Plug midplane field **17 T**, hot-deuteron density
  **4.16×10²¹ m⁻³**, perpendicular temperature **90 keV**, parallel temperature **45 keV** (anisotropy **A = 2.0**),
  electron temperature **89.7 keV**, effective mirror ratio **4.61** (loss-cone half-angle **27.76°**), plug density
  ratio **16**, deuteron cyclotron frequency **129.6 MHz**, frequency ratio ω_pi/Ω_ci **73.7** (the strong-DCLC-drive
  regime), perpendicular ion beta **0.52** (a genuinely high-β plug, so the electromagnetic AIC branch cannot be
  dismissed), thermal gyroradius **3.6 mm**. The plug is built behind the **26.49 T** no-insulation REBCO plug coil.
- **The DCLC stabilization boundary, gate BU-L2-A5.** Warm-plasma streaming stabilizes DCLC through a sharp, monotonic
  boundary f_crit(L_n/ρ_i): the critical warm fraction runs **12.3%** at L_n/ρ_i 16, **8.95%** at 20, **6.78%** at 24,
  **5.96%** at 26, **4.73%** at 30 and **1.67%** at 50. The design **6.25%** warm fill (= 1/16) sits **on the knee** at
  **(L_n/ρ_i)_c = 25.3** (a physical plug-edge scale **L_n ≈ 9.1 cm**): it clears DCLC for broader gradients and fails
  for any steeper one. This is a **marginal pass, reported as such**, with an on-knee residual of about **0.034 Ω_ci**
  at the demanding gradient.
- **The residual AIC branch, gate BU-L2-A7 / AG-CX-07.** A weak, anisotropy-driven AIC residual at
  **γ/Ω_ci ≈ 0.037** persists flat across the warm fill (f_w = 0 to 10%, R² ≥ 0.987), roughly an order of magnitude
  (a factor ~13 in saturated amplitude) below the undriven DCLC rate. A warm fill does not quench it.
- **An actuator that removes the AIC residual, gate AG-CX-03.** Because the AIC drive is the temperature anisotropy,
  it responds to an energetic, near-isotropic kinetic stabilizer rather than to cold fill. The PIC sweep shows a
  monotonic quench, **γ/Ω_ci 0.037 → 0.024 → 0.011 → suppressed** at stabilizer fraction 0 → 0.15 → 0.30 → 0.45, with
  the saturated amplitude falling from **145× to 3×** the thermal level; a stabilizer fraction of about **0.3 to 0.45**
  removes the residual entirely.
- **Cross-code agreement, gates BU-L2-A5/A7.** The reduced dispersion solver returns a DCLC γ = 0 warm-fill threshold
  of **5.9%**, reproducing the dispersion-plus-PIC result **6.25% (= 1/16)** within model accuracy, and the AIC
  residual agrees between the two independent PIC codes at **γ/Ω_ci ≈ 0.037**. For a pure Maxwellian the solver
  reproduces the analytic susceptibility to **≤ 1.2×10⁻⁶** and returns no growing root.

## The honest gate
The plug microstability is **marginal but bounded**, and measured against a definitive stability boundary rather than
asserted. The design fill sits on the DCLC knee: the marginal pass is conditional on the plug-edge gradient being
broad enough, L_n/ρ_i ≥ 25.3, and that gradient is an **input** from edge-transport profiles rather than an output of
this stability analysis. The anisotropy-driven AIC residual is a **managed caveat**, removed by an energetic kinetic
stabilizer, not a showstopper. The separate plug-**potential** requirement (that the plug can raise a sufficient
ambipolar potential) is a distinct gate and is not addressed or retired here. The burner's neutron-source performance
(neutron fraction **5.44%**) is independent of this microstability gate.

## Contents of this package
```
KFE-061_README.md             this file
KFE-061_CITATION.cff          machine-readable citation
KFE-061_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-061_RELATED.md            human-readable interlink index
KFE-061_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-061_REPRODUCE.md          environment + step-by-step re-run
KFE-061_DATA_DICTIONARY.md    field definitions for every data file
KFE-061_NOTICE.md             copyright + rights + no-competing-interests
KFE-061_LICENSE               Apache-2.0 (code / scripts)
KFE-061_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-061_CONTACT.md            public contact -> /contact
KFE-061_MANIFEST.txt          file list (generated)
KFE-061_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-061_public_anchors.json
data/     KFE-061_canonical_anchors.csv · KFE-061_boundary.csv · KFE-061_aic.csv · KFE-061_stabilizer.csv · KFE-061_verification.csv · KFE-061_gates.csv/.json
figures/  KFE-061_fig1_boundary.{png,svg} · KFE-061_fig2_aic.{png,svg} · KFE-061_fig3_stabilizer.{png,svg} · KFE-061_figures_index.csv
scripts/  KFE-061_make_figures.py · KFE-061_verify_canon.py · KFE-061_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-061_make_figures.py        # regenerate all three figures from data/
python3 KFE-061_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials
resolve in the Physics De-Risking Register (KFE-001). The product lines are named by function: the burner (Aegis and
MetroVolt) is the power machine; the breeder (Hyperion) is a separate machine with a fuel mission and makes no
net-electricity claim. The plug microstability gate treated here is separable from the burner neutron-source
performance. The dispersion and PIC solves ran on a GPU high-performance-computing campaign; no hardware model or
vendor is named, and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**

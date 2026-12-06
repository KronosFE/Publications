# KFE-085: Runtime Assurance with Signed-Ledger Provenance for Autonomous Fusion Control

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.78.
DOI **10.5281/zenodo.24546915** (supersedes 10.5281/zenodo.22645817).
Authors: P. I. Ford and G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).
Product line: **Cross-cutting** (computation and control; the last line of defense beneath the AI).

## What this is
The **last-line-of-defense layer** of the Kronos autonomous-control stack: the discipline that lets a learned fusion
controller be deployed without betting safety on it. A certified, non-learned control-barrier clamp sits at the base of
the loop and has the last word; a hardware quench-dump failsafe with no AI in its path sits beneath even that; and every
decision is written to a signed, hash-chained ledger so it can be audited and replayed. Autonomy in a nuclear plant is
acceptable only if a certified component always has the last word, and only if every action it allows is on an
incorruptible record. This record turns that principle into a demonstrated backbone with a proven invariance lemma, a
dual-rate software-and-hardware enforcement path, a provenance-conditional safety result, and a machine-readable
extrapolation ledger.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The certified clamp, gates KX-L1-A13 (breeder) and KX-L1-A13-BU (burner).** A minimally-invasive quadratic program
  with the closed-form scalar solution `u* = med(u_min, min(u_tilde, u_bar(x)), u_max)` and a proven discrete-time
  forward-invariance lemma. Across the frozen anchor the projection catches **3000 of 3000** injected unsafe actions with
  **0** escapes in **150,000** steps.
- **The breeder backbone, gate KX-L1-A13.** Against a disturbance that drives an uncertified greedy controller across the
  normalised-pressure limit (ceiling beta_N = 3.5) on **50 of 100** steps to a peak **4.200**, the clamp holds **0 of
  100** violations with barrier margin minimum **+0.000**, using authority **u in [1.061, 1.250]** and never reaching the
  floor **u_min = 0.5**. Design point I_p **9.66 MA**, Q **3.076**, P_fus **85.04 MW**, delta **-0.30**, B_0 **8 T**,
  centrepost peak field **16.84 T**, normalised beta **1.532**.
- **The burner backbone, gate KX-L1-A13-BU.** On the D-3He tandem-mirror burner, a physically distinct machine with its
  own **26.49 T** end-plug magnet, greedy heating reaches central-cell beta **0.702** and violates on **95 of 100** steps
  while the clamp holds the limit (ceiling 0.60) with **0 of 100** violations, keeping the machine on the high side of the
  engineering-gain ridge (Q_E 1.318, falling to 0.885 at 120 keV).
- **The dual-rate clamp and hardware failsafe, gate KX-L1-A13.** Enforcement on a software tier at about **42 microseconds**
  and a hardware look-up-table tier at about **0.055 microseconds** that is the safety floor, with a sensor-tripped
  quench dump beneath both that has no AI in its path.
- **Provenance is load-bearing for safety, gate KX-L1-A13.** Forward invariance holds on **10 of 10** lineage-gated
  calibrations and only **1 of 10** without the gate.
- **The extrapolation ledger, gate KX-L1-A7.** A nine-device post-diction gives an experiment-to-prediction confinement
  ratio **1.19 +/- 0.21** (range 0.93 to 1.46) within the IPB98(y,2) **+/-15%** fit scatter; the breeder reaches
  **1.48x** in field, **3.9x** in current and **2.0x** in density beyond the validated ledger.
- **Numerical verification.** The explicit-Euler clamp integrator is verified by the method of manufactured solutions at
  observed order **p = 1.00**.

## What's here
| Folder | Contents |
|--------|----------|
| `inputs/` | `KFE-085_public_anchors.json`: the frozen public anchor deck (design points, clamp results, ledger, latency, seed). |
| `data/`   | Result CSVs: breeder clamp trace, burner beta/Q_E map, extrapolation post-diction and reach, provenance-conditional, latency ladder, MMS convergence, assurance-layer table. |
| `figures/`| The three package figures (PNG + SVG) and `KFE-085_figures_index.csv`. |
| `scripts/`| `KFE-085_make_data.py` (regenerate the CSVs), `KFE-085_make_figures.py` (regenerate the figures), `KFE-085_verify_canon.py` (check the paper holds the frozen anchors), `KFE-085_reproduce.ipynb` (one-click figure regeneration). |

## Reproduce
See `KFE-085_REPRODUCE.md`. Deterministic seed **20260726**; `python3 -I scripts/KFE-085_make_data.py` then
`python3 -I scripts/KFE-085_make_figures.py` regenerates the data and figures.

## Provenance & validation
See `KFE-085_PROVENANCE.md`. Related Kronos work: `KFE-085_RELATED.md`. Public contact:
kronosfusionenergy.com/contact.

## Firewall
Public baseline only. No financials, no patent or intellectual-property language, no supply-chain or CAD content, no
compute-spend figures, no legal or review notes. The breeder (Hyperion) is a neutron source with a fuel-breeding
mission and makes no net-electricity claim; the burner engineering gain Q_E is a fusion-engineering ratio, not a
net-electricity claim. Competing interests: the author declares no competing financial interests.

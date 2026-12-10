# KFE-044: A Stacked Detachment Portfolio for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.37.
DOI **10.5281/zenodo.24546853** (supersedes 10.5281/zenodo.22645742).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The divertor power-exhaust case for **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder. Exhausting the power that crosses the separatrix without melting the target is the binding
engineering risk of a small, high-power-density machine: the scrape-off layer is a fraction of a millimetre
wide and the parallel heat flux is an order of magnitude above any bare-material limit. This record treats the
divertor as a **requirement closed by a bounded portfolio**, not as a solved number. It derives the reduced-order
chain that sets the requirement, shows analytically how three geometric power-spreading levers compose, walks the
required argon seed down a ladder from 6.4% to about 0.5%, turns that ladder into a Monte-Carlo closure
probability, cross-checks it with four independent one-dimensional codes, and names the one two-dimensional
confirmation that remains.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly
to the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Exhaust requirement, gate HX-14.** The design-basis heat-flux width is lambda_q = **0.337 mm**, giving a
  parallel heat flux q_par = **12 GW/m2**; a conservative reduced two-point width (0.21 mm) gives
  **27.4 GW/m2**. The unmitigated attached target load is **1370 MW/m2** (single null) and **171 MW/m2**
  (Super-X, f_x = 8), both far above the ~10 MW/m2 water-cooled CuCrZr limit (serial BV-06). A conventional
  single-null divertor would demand an argon seed near **6.4%** to detach, several times the tolerable level.
- **The composition rule (governing equations).** The Lengyel seed integral makes the required impurity
  concentration scale as the square of the target-directed parallel flux, so any geometric factor that reduces
  the flux by g reduces the required seed by nearly g-squared. Three levers compose multiplicatively in flux and
  quadratically in seed: a **Super-X** long leg (toroidal flux expansion and a longer connection length), a
  **double null** (splits the exhaust over two strike points), and a **snowflake-like** second-order null
  (poloidal flux expansion).
- **The argon-seed ladder, gate BR-L2-A11-SUM.** Required argon seed as the levers stack:
  **6.4%** (single null) -> **2 to 3%** (Super-X) -> **~1%** (Super-X x double null) -> **~0.5%** (Super-X x
  double null x snowflake), with the double-null power split (steady target flux **8.0 -> 4.4 MW/m2**, factor
  1.8, serial BR-CX-02) the dominant lever.
- **Closure probability, gate BR-SX-09.** A **N = 4000** Monte-Carlo propagation of the input uncertainties
  returns the probability that the required argon seed closes at or below 0.5%: **0%** for Super-X alone,
  **52%** for Super-X x double-null, and **95%** for the full stack.
- **Four-code one-dimensional agreement, gates HX-14b / BR-L2-A21 / HX-15.** SD1D/Hermes-3 (BOUT++) detaches
  with **< 0.5% N** at a 5 GW/m2 throat flux (target to **1.9 eV**); the self-written solver gives ~1.0% N and
  the analytic Lengyel integral ~0.8% N at the full 27 GW/m2; UEDGE confirms seeding is mandatory (target
  14.4/5.3/1.05 eV, compression n_t/n_u about 31, 1-D arbiter about 27). All four agree a sub-one-percent seed
  detaches.
- **Second closing path, gates HX-16 / BR-SX-09.** A flowing-lithium vapor-box divertor caps the handled flux
  at the lithium evaporation limit (**2.8 / 4.9 / 6.7 MW/m2** at 2 / 5 / 10 m/s film velocity) and caps a
  31 MW/m2 incident flux to **0.16 MW/m2** at the wall. A CFD solve on the real cassette (serial P3-CFD-02)
  confirms a 0.5% argon detached solution is necessary and sufficient, with the CuCrZr interface at **278 C**
  (+72 C margin).

## The honest finding
The decisive test is a two-dimensional edge-transport-and-neutral calculation of the stacked configuration
(SOLPS-ITER, B2.5-EIRENE). That calculation was blocked: the supplied equilibrium was core-bounded with no
magnetic X-point, so the grid generator could not build divertor legs. A free-boundary Super-X equilibrium with
a genuine X-point has since been constructed (config 22021), which unblocks the two-dimensional run. Until it
lands, the one-dimensional screening and its four-code cross-check establish direction and approximate
magnitude, and **no two-dimensional detachment number is credited**. A lesser caveat: the SD1D cross-check ran
at a reduced throat flux for numerical-stiffness reasons, so the full-flux point is carried by the self-written
and Lengyel solvers. Neither caveat reopens the design: the divertor moves from impossible to hard but bounded.

## Contents of this package
```
KFE-044_README.md             this file
KFE-044_CITATION.cff          machine-readable citation
KFE-044_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-044_RELATED.md            human-readable interlink index
KFE-044_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-044_REPRODUCE.md          environment + step-by-step re-run
KFE-044_DATA_DICTIONARY.md    field definitions for every data file
KFE-044_NOTICE.md             copyright + rights + no-competing-interests
KFE-044_LICENSE               Apache-2.0 (code / scripts)
KFE-044_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-044_CONTACT.md            public contact -> /contact
KFE-044_MANIFEST.txt          file list (generated)
KFE-044_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-044_public_anchors.json
data/     KFE-044_canonical_anchors.csv · KFE-044_seed_ladder.csv · KFE-044_target_flux.csv · KFE-044_montecarlo.csv · KFE-044_cross_method.csv · KFE-044_gates.csv/.json
figures/  KFE-044_fig1_seed_ladder.{png,svg} · KFE-044_fig2_target_flux.{png,svg} · KFE-044_fig3_montecarlo.{png,svg} · KFE-044_figures_index.csv
scripts/  KFE-044_make_figures.py · KFE-044_verify_canon.py · KFE-044_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-044_make_figures.py        # regenerate the three figures from data/
python3 KFE-044_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and
no legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its
gate serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no
net-electricity claim, and economics is reported separately and is not part of this deposit. The computationally
dominant edge-code sweeps ran on a GPU high-performance-computing campaign; the reduced-order two-point and
Lengyel engine and the one-dimensional solvers ran on commodity CPU.

Contact: **https://www.kronosfusionenergy.com/contact**

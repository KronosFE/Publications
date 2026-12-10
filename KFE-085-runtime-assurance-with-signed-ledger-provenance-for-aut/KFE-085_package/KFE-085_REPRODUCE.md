# Reproduce, KFE-085

The demonstrated clamp traces, the extrapolation-ledger post-diction and the numerical verification are frozen anchors
(KX-L1-A13, KX-L1-A13-BU, KX-L1-A7) and are regenerable from this package with the deposited scripts. Everything is
deterministic under the fixed seed 20260726.

## Environment
- Python 3.9 or newer.
- `matplotlib` (figures only; the data step needs only the standard library).
- No network access required. Run each script with `-I` (isolated mode) so it ignores any stray local modules.

## Steps
1. Regenerate the frozen result CSVs:

       python3 -I scripts/KFE-085_make_data.py       # writes data/*.csv

   This reproduces, from the register anchors and the seeded disturbance, the breeder clamp trace (0/100 vs 50/100,
   peak 4.200, authority [1.061, 1.250]), the burner beta_c/Q_E map (crossing 0.60 at ~105.2 keV, greedy 0.702), the
   nine-device extrapolation post-diction (mean 1.19, range 0.93 to 1.46), the reach factors, the provenance-conditional
   table (10/10 vs 1/10), the dual-rate latency ladder, the MMS convergence (p = 1.00) and the assurance-layer table.
   The script asserts the key anchor values, so it fails loudly if any drifts.

2. Regenerate the three package figures:

       python3 -I scripts/KFE-085_make_figures.py    # writes figures/*.png and *.svg

   Reads `data/*.csv` and produces fig1 (breeder clamp trace), fig2 (burner map) and fig3 (extrapolation post-diction)
   as PNG and SVG, plus `figures/KFE-085_figures_index.csv`.

3. Check the paper holds the frozen anchors and is firewall-clean:

       python3 -I scripts/KFE-085_verify_canon.py    # scans the paper HTML

   Confirms the required public-canon values are present and the competing-interests line is exact. (The full internal
   firewall sweep, which enumerates the forbidden internal values, runs at build time and is not part of this public
   package.)

4. One-click figure regeneration from the notebook:

       jupyter nbconvert --to notebook --execute scripts/KFE-085_reproduce.ipynb

## Expected outputs
- `data/` eight CSVs; `figures/` three PNG + three SVG + the figures index.
- Re-running is bit-for-bit stable under the fixed seed; checksums match `KFE-085_CHECKSUMS.sha256` for the frozen files
  (the figure PNG/SVG bytes may differ across matplotlib or freetype versions; the underlying data CSVs do not).

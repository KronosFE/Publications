# Reproduce, KFE-106

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The record reproduces its
**figures**; the underlying verification gates are re-run upstream with the named reference codes (see `KFE-106_PROVENANCE.md`) and frozen here as
public-canon anchors. The CGYRO linear case reproduces its shipped benchmark byte-identically in the upstream campaign.

## Environment
- **OS:** any (macOS / Linux / Windows)
- **Python:** 3.9 or newer
- **Dependencies:** `matplotlib` (for the figures). The CSV/JSON data read with the standard library.
  Optional: `jupyter` to run the notebook.

```bash
python3 -m pip install matplotlib        # only dependency
```

## Steps
```bash
cd scripts

# 1) regenerate all three figures from data/
python3 KFE-106_make_figures.py
#    -> ../figures/KFE-106_fig1_catalog.{png,svg}
#    -> ../figures/KFE-106_fig2_mc_convergence.{png,svg}
#    -> ../figures/KFE-106_fig3_agreement.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-106_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-106_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the 47-solver catalog by physics domain, nine horizontal bars summing to 47; the core-turbulence, equilibrium, neutronics and
  materials domains are highlighted as the anchor-carrying domains.
- **Figure 2**: the Monte-Carlo standard-error law; the frozen 3-D balance (net TBR 1.026) and the CAD-faithful DAGMC chain (net TBR 1.014) both sit
  on the square-root-N line near the 0.004 tally target.
- **Figure 3**: the cross-check agreement; the CGYRO growth rate and the reduced-order anchors reproduce to the digits carried (ratio 1.000), the
  net TBR sits just inside its band at 1.014/1.026, and the near-zero divertor-alloy formation energy is compared on its absolute scale
  (0.002 eV/atom).
- **Canon check**: passes; all required public values present and the competing-interests statement exact.

## Data inputs
- `data/KFE-106_catalog.csv`, the 47-solver catalog by domain (code list and count per domain, and whether the domain carries an anchor), drives
  Figure 1.
- `data/KFE-106_mc_convergence.csv`, the Monte-Carlo standard-error curve and the two frozen neutronics runs, drives Figure 2.
- `data/KFE-106_agreement.csv`, the independent-to-reference ratios for every headline cross-check, drives Figure 3.
- `data/KFE-106_provenance.csv`, the role/version/reference-benchmark triple for the anchor-carrying solvers.
- `data/KFE-106_repro_checks.csv`, the worked reproducibility results; `data/KFE-106_anchors.csv`, the 19/19 frozen-anchor subset.
- `data/KFE-106_gates.csv`/`.json`, the public verification-backbone gate roster (verdict and domain per gate).
- `data/KFE-106_canonical_anchors.csv`, `inputs/KFE-106_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-106_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-106_CHECKSUMS.sha256
```

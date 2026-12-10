# Reproduce, KFE-030

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-030_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-030_make_figures.py
#    -> ../figures/KFE-030_fig1_budget.{png,svg}
#    -> ../figures/KFE-030_fig2_refrigeration.{png,svg}
#    -> ../figures/KFE-030_fig3_stress.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-030_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-030_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the centrepost thermal budget by conductor choice on a log axis: a fully-resistive post about
  282 MW, a hybrid about 39 MW, and a fully superconducting REBCO post
  about 5 MW, whose refrigeration input runs from about 55 MW (all at 80 K) to about 1.3 GW (all at 4.5 K).
- **Figure 2**: the Carnot penalty by temperature stage: about 263 W/W at 4.5 K, about 56 W/W at 20 K, and about
  11 W/W at 80 K for a real plant at efficiency fraction 0.25 (Carnot bounds 65.7, 14.0, 2.75); interception at
  80 K is about 24 times cheaper than at 4.5 K.
- **Figure 3**: the combined thermal and electromagnetic von Mises stress versus quench hot-spot temperature, from
  the 84 MPa electromagnetic floor to 245 MPa at a 63 K hot-spot (safety factor 3.3) and 476 MPa at a 200 K hot-spot
  (safety factor 1.7), against the 800 MPa allowable.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-030_budget.csv`, the conductor-choice thermal budget, drives Figure 1.
- `data/KFE-030_refrigeration.csv`, the stage Carnot penalties, drives Figure 2.
- `data/KFE-030_quench.csv`, the cryogenic-structural stress curve and the detection operating points, drives
  Figure 3.
- `data/KFE-030_gates.csv`/`.json`, the public cold-mass gate roster (verdict and domain per gate).
- `data/KFE-030_canonical_anchors.csv`, `inputs/KFE-030_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-030_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-030_CHECKSUMS.sha256
```

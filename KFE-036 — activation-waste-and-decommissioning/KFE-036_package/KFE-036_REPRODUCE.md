# Reproduce, KFE-036

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying activation gates are re-run upstream with the named codes (see
`KFE-036_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-036_make_figures.py
#    -> ../figures/KFE-036_fig1_activity.{png,svg}
#    -> ../figures/KFE-036_fig2_waste_index.{png,svg}
#    -> ../figures/KFE-036_fig3_clearance.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-036_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-036_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the specific-activity decay of the first wall and breeder zone at the two-full-power-year exposure; the
  first wall falls from 3.13 x 10^14 Bq/kg at shutdown to 4.97 x 10^7 at one hundred years, with the ex-tritium breeder
  curve lower still.
- **Figure 2**: the NRC 10 CFR 61 Class-C waste index by component on a log axis; the largest is the ceramic breeder at
  9.4 x 10^-3, two orders of magnitude below the greater-than-Class-C boundary of 1.
- **Figure 3**: the waste-class descent of the low-activation high-entropy-alloy structure; intermediate-level at one
  year, low-level at ten, clearable at one hundred, with a long-lived isotopic fraction of zero, against a reference
  alloy that stays intermediate-level indefinitely.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-036_activity.csv`, the specific-activity and decay-heat trajectories, drives Figure 1.
- `data/KFE-036_waste_index.csv`, the per-component 10 CFR 61 Class-A and Class-C indices, drives Figure 2.
- `data/KFE-036_clearance.csv`, the waste-class routing timeline for the qualified and reference alloys, drives Figure 3.
- `data/KFE-036_gates.csv`/`.json`, the public activation and waste gate roster (verdict and domain per gate).
- `data/KFE-036_canonical_anchors.csv`, `inputs/KFE-036_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-036_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-036_CHECKSUMS.sha256
```

# Reproduce, KFE-023

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-023_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-023_make_figures.py
#    -> ../figures/KFE-023_fig1_trade.{png,svg}
#    -> ../figures/KFE-023_fig2_quench.{png,svg}
#    -> ../figures/KFE-023_fig3_rami.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-023_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-023_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the coverage-versus-protection trade. Net TBR falls from 1.196 (5 cm tungsten-carbide shield) to
  1.097 (40 cm) while centrepost life at the Fischer onset threshold (3.9e22 n/m2) rises from 0.0048 to 0.194 fpy
  on a logarithmic axis; net TBR stays above unity across the whole scan and the binding constraint is centrepost
  life, not breeding.
- **Figure 2**: fused quench detection. The strain-rate and magnetization channels carry window-statistic
  signal-to-noise of 2.00 and 2.78, and their quadrature fusion reaches 3.43 and triggers at 0.089 s (47 K), a
  2.935 s lead over voltage detection at 3.024 s (174 K), inside the 3.672 MA2s MIITs budget at fused SNR 322.5.
- **Figure 3**: scheduled-swap plant availability. 0.5825 (dedicated) and 0.5904 (merged) at the design cadence,
  0.6382 and 0.6477 at the mid-current cadence, all sitting honestly below the continuous-duty reference of 0.69.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-023_trade.csv`, the coverage-versus-protection scan, drives Figure 1.
- `data/KFE-023_quench.csv`, the fused-detector channels and trigger times, drives Figure 2.
- `data/KFE-023_rami.csv`, the swap-availability cases, drives Figure 3.
- `data/KFE-023_gates.csv`/`.json`, the public centrepost-integrity gate roster (verdict and domain per gate).
- `data/KFE-023_canonical_anchors.csv`, `inputs/KFE-023_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-023_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-023_CHECKSUMS.sha256
```

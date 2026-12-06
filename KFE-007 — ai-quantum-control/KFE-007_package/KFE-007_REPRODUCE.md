# Reproduce, KFE-007

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics and computational gates are re-run
upstream with the named reference codes (see `KFE-007_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-007_make_figures.py
#    -> ../figures/KFE-007_fig1_cbf_clamp.{png,svg}
#    -> ../figures/KFE-007_fig2_tier1_bars.{png,svg}
#    -> ../figures/KFE-007_fig3_quantum_ladder.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-007_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-007_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: safe-set escapes, 50/100 and 5000/5000 unclamped against 0 clamped in both cases.
- **Figure 2**: Tier-1 surrogate metrics, flux surrogate R^2 0.998, graph network AUC 0.980, fused precursor
  AUROC 0.992, each clearing its acceptance bar.
- **Figure 3**: the quantum resource ladder, 11-19 logical qubits (Vlasov, near-term) through ~44 and ~238
  (frontier) to 80-160 (post-2035).
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-007_cbf_clamp.csv`, drives Figure 1.
- `data/KFE-007_tier1_results.csv`, drives Figure 2.
- `data/KFE-007_quantum_resources.csv`, drives Figure 3.
- `data/KFE-007_gates.csv`/`.json`, the 14-gate validator roster (verdict and domain per gate).
- `data/KFE-007_canonical_anchors.csv`, `inputs/KFE-007_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-007_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-007_CHECKSUMS.sha256
```

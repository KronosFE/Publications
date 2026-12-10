# Reproduce, KFE-002

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics gates are re-run upstream with the
named codes (see `KFE-002_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate both figures from data/
python3 KFE-002_make_figures.py
#    -> ../figures/KFE-002_fig1_nt_confinement.{png,svg}
#    -> ../figures/KFE-002_fig2_breeding_ladder.{png,svg}

# 2) verify the paper holds public canon, carries no forbidden value, and the
#    competing-interests line is exact
python3 KFE-002_verify_canon.py
#    -> "OK: public canon anchors present; no forbidden value; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-002_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: three range bars, ion ~40–45 %, electron ~79–80 %, collisionality 56–66 %
  (negative-triangularity suppression vs the positive-triangularity twin).
- **Figure 2**: the breeding ladder, net TBR rising from 1.026 (literal recipe) to 1.42 (advanced blanket),
  with the per-unit export bar at 1.2097.
- **Canon check**: passes; all required public values present, no forbidden internal value.

## Data inputs
- `data/KFE-002_nt_confinement.csv`, drives Figure 1.
- `data/KFE-002_breeding_ladder.csv`, drives Figure 2.
- `data/KFE-002_gates.csv`/`.json`, the 32-gate public breeder roster (verdict and domain per gate).
- `data/KFE-002_canonical_anchors.csv`, `inputs/KFE-002_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-002_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-002_CHECKSUMS.sha256
```

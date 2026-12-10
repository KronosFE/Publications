# Reproduce, KFE-001

Everything in this package regenerates from the public-safe data with no network access and no
proprietary inputs. The register reproduces its **figures and roster**; the underlying physics gates
are re-run upstream with the named codes (see `KFE-001_PROVENANCE.md`) and frozen as public-canon
anchors.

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
python3 KFE-001_make_figures.py
#    -> ../figures/KFE-001_fig1_confinement_quartet.{png,svg}
#    -> ../figures/KFE-001_fig2_roster_census.{png,svg}

# 2) verify the paper holds public canon and leaks nothing
python3 KFE-001_verify_canon.py
#    -> "OK: canon present, no forbidden values, competing-interests exact, no leaks."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-001_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: four range bars: ion ~40–45 %, electron ~79–80 %, collisionality 56–66 %,
  spectrum 31–60 % (negative-triangularity suppression vs the positive-triangularity twin).
- **Figure 2**: the public roster by verdict (majority reproduced) and by machine
  (breeder / burner / shared).
- **Canon check**: passes; all required public values present, no forbidden internal value.

## Data inputs
- `data/KFE-001_confinement_quartet.csv`, drives Figure 1.
- `data/KFE-001_gates.csv`, drives Figure 2 and the paper's interactive roster.
- `data/KFE-001_canonical_anchors.csv`, `inputs/KFE-001_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-001_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-001_CHECKSUMS.sha256
```

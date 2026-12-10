# Reproduce, KFE-108

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying gate evaluations, the min-max search, and the high-fidelity anchors are
re-run upstream with the named codes (see `KFE-108_PROVENANCE.md`) and frozen here as public-canon screening-bound
anchors. Every headline is a conservative reduced-order screening bound, not a banked high-fidelity result.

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

# 1) regenerate all four figures from data/
python3 KFE-108_make_figures.py
#    -> ../figures/KFE-108_fig1_margins.{png,svg}
#    -> ../figures/KFE-108_fig2_w1.{png,svg}
#    -> ../figures/KFE-108_fig3_tbr.{png,svg}
#    -> ../figures/KFE-108_fig4_plug.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-108_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-108_reproduce.ipynb
```

## Expected outputs
- **Figure 1** (binding-margin map): normalised gate margins at the frozen design point; the breeder current-drive
  (0.72), tritium closure (0.98) and materials-test rate (0.96), and the burner plug-density entry gate (1/16), fall
  below the pass line, while the external-kink margin clears at 1.15.
- **Figure 2** (W1): the current-drive burden falls from 118.5 MW to 50 MW (a 58 percent reduction), below the 85.04 MW
  fusion power, at the advanced beta-headroom point, while the 14 MeV source rises 1.68x.
- **Figure 3** (W2): a multiplier-independent margin stack lifts net TBR from the literal recipe 1.026 to a sub-additive
  upper bound 1.204, above the 1.05 self-sufficiency line.
- **Figure 4** (burner plug): a hot-electron thermal barrier lowers the required plug-to-central density ratio from 16 to
  about 3.5, and a centrifugal rotating mirror removes the gate entirely (about 1.0).
- **Canon check**: passes; all required public values present and the competing-interests statement exact.

## Data inputs
- `data/KFE-108_margins.csv`, the normalised gate margins at the frozen point, drives Figure 1.
- `data/KFE-108_w1_currentdrive.csv`, the current-drive burden and the beta-headroom levers, drives Figure 2.
- `data/KFE-108_tbr_stack.csv`, the multiplier-independent tritium-closure stack, drives Figure 3.
- `data/KFE-108_plug_alt.csv`, the burner plug-density alternatives, drives Figure 4.
- `data/KFE-108_gates.csv`/`.json`, the public red-team gate roster (verdict and domain per gate).
- `data/KFE-108_canonical_anchors.csv`, `inputs/KFE-108_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-108_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-108_CHECKSUMS.sha256
```

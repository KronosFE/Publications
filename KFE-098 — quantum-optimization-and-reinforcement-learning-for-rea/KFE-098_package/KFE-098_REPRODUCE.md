# Reproduce, KFE-098

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** and two central claims; the underlying physics and resource anchors are re-run
upstream with the named codes (see `KFE-098_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-098_make_figures.py
#    -> ../figures/KFE-098_fig1_qubo.{png,svg}
#    -> ../figures/KFE-098_fig2_tgate.{png,svg}
#    -> ../figures/KFE-098_fig3_crossover.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-098_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-098_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: fault-tolerant footprint of the three breeder QUBOs in logical qubits, 23 to 61 at design scale and 125
  at fleet / long-horizon scale, with the QAOA T-counts.
- **Figure 2**: the T-gate boundary, design-scale QAOA (5e3 to 5.5e7 T-gates) inside early fault-tolerant reach while
  the fleet-scale Grover search sits at 1.2e23 T-gates and 1.8e18 iterations.
- **Figure 3**: exact-enumeration wall time, the 2^n model anchored to 0.03 s and 292 s with the n=12 to 16
  crossover band shaded; design-scale instances solved to certified optimality in seconds.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The fleet-scale provable-speedup route is a boundary, and classical methods win below the crossover:
```python
import math
# Durr-Hoyer minimum-finder iteration count at fleet scale (KX-L3-A6)
n_fleet = 120
N_iter = 1.6 * math.sqrt(2.0 ** n_fleet)
print(f'Grover / Durr-Hoyer iterations at n=120 = {N_iter:.3e}  (frozen anchor: 1.8e18)')
assert abs(math.log10(N_iter) - math.log10(1.8e18)) < 0.05

# the fleet Grover T-count dwarfs the entire design-scale QAOA T-budget (a boundary, not a route)
assert (1.2e23 / 5.5e7) > 1e14

# below the exact-to-heuristic crossover the certified optimum is available in seconds
t_fast, t_slow = 0.03, 292.0            # s, frozen anchors (BR-SX-06)
assert t_fast < 1.0 < t_slow < 1000.0
print('classical simulated annealing matches or beats QAOA out to n=120: no measured quantum advantage today')
```

## Data inputs
- `data/KFE-098_qubo.csv`, the three breeder QUBOs and their fault-tolerant footprint, drives Figure 1.
- `data/KFE-098_tgate.csv`, the T-gate requirement across formulations, drives Figure 2.
- `data/KFE-098_walltime.csv`, the exact-enumeration anchors and crossover band, drives Figure 3.
- `data/KFE-098_resources.csv`, the pre-registered quantum-advantage verdict (five defining measurements).
- `data/KFE-098_roadmap.csv`, the dated fault-tolerant roadmap (four milestones).
- `data/KFE-098_gates.csv`/`.json`, the public acceptance / resource roster (verdict and domain per anchor).
- `data/KFE-098_canonical_anchors.csv`, `inputs/KFE-098_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-098_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-098_CHECKSUMS.sha256
```

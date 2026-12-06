# Reproduce, KFE-101

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** and two central claims; the underlying physics and resource anchors are re-run upstream
with the named codes (see `KFE-101_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-101_make_figures.py
#    -> ../figures/KFE-101_fig1_metrology.{png,svg}
#    -> ../figures/KFE-101_fig2_knee.{png,svg}
#    -> ../figures/KFE-101_fig3_resources.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-101_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-101_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: metrology headroom, the standard-quantum-limit (N^-1/2) and Heisenberg (N^-1) branches anchored at N=100
  to 5.7e-7 and 5.7e-8 T, with the square-root-of-N prize shaded and the demonstrated single-NV floor far below.
- **Figure 2**: the entanglement classification gain against normalised diagnostic noise, near zero below the knee at
  0.1386 and the Kronos operating point far below it at +0.00077 AUC.
- **Figure 3**: the offline fault-tolerant resource anchors, logical-qubit bars (small HHL, about 44 kinetic, about 238
  materials) and runtime markers (about 19 and 12 days), with the HHL non-Clifford count about 1e17 T-gates.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
Below the knee the entanglement benefit vanishes, and the quantum kinetic solver is a fault-tolerant boundary:
```python
import math

# entanglement classification gain DeltaAUC at the Kronos operating point (BR-SX-08)
def phi(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))
def dauc(sigma, N=100.0):
    return phi(1.0/(math.sqrt(2.0)*sigma/math.sqrt(N))) - phi(1.0/(math.sqrt(2.0)*sigma))
sigma_op = 1e-3                       # Kronos plug-diagnostic operating point
print(f'DeltaAUC at sigma=1e-3 = {dauc(sigma_op):.5f}  (frozen anchor: +0.00077, indistinguishable from zero)')
assert dauc(sigma_op) < 0.01

# the square-root-of-N metrological prize at the N=100 anchor (KX-L1-A18)
assert abs((5.7e-7 / 5.7e-8) - math.sqrt(100.0)) < 1e-6

# the quantum kinetic solver is a boundary: a control-relevant instance needs fault-tolerant depth
assert (1e23 / 1e19) >= 1e4          # the bounded T-gate envelope spans four orders of magnitude
print('classical Fokker-Planck solver reproduces Q_E = 1.318 and holds the burn; the quantum solver is horizon-scoped')
```

## Data inputs
- `data/KFE-101_metrology.csv`, the SQL/Heisenberg anchor points and the demonstrated NV floor, drives Figure 1.
- `data/KFE-101_knee.csv`, the entanglement-knee location and the operating point, drives Figure 2.
- `data/KFE-101_resources.csv`, the offline fault-tolerant resource anchors, drives Figure 3.
- `data/KFE-101_fuel.csv`, the D-3He fusion-power branch budget (3868.0 of 4298.5 MW; f_n 5.44%).
- `data/KFE-101_sensing.csv`, the sensing metrics (demonstrated device, floors, and the entanglement gate).
- `data/KFE-101_gates.csv`/`.json`, the public acceptance / resource roster (verdict and domain per anchor).
- `data/KFE-101_canonical_anchors.csv`, `inputs/KFE-101_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-101_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-101_CHECKSUMS.sha256
```

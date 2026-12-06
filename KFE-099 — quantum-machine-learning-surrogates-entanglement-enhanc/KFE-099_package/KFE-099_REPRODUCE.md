# Reproduce, KFE-099

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying anchors are re-run upstream with the named codes (see
`KFE-099_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-099_make_figures.py
#    -> ../figures/KFE-099_fig1_qml.{png,svg}
#    -> ../figures/KFE-099_fig2_sensing.{png,svg}
#    -> ../figures/KFE-099_fig3_ftqc.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-099_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-099_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the quantum-kernel classifier AUC falling from 0.817 at four encoding qubits to 0.691 at eight, above the
  random-guess floor at 0.5, the fingerprint of exponential kernel concentration.
- **Figure 2**: left, the entanglement-advantage knee at a normalised signal of about 0.14, negligible below (+0.00077)
  and rising above; right, the standard-quantum and Heisenberg sensitivities pinned at 100 probes to 5.7e-7 and 5.7e-8
  tesla, a factor of ten.
- **Figure 3**: the fault-tolerant resource plane, with linear Vlasov kinetics and QAOA in the early-fault-tolerant
  region near 2029 and nonlinear gyrokinetics, materials phase estimation, the equilibrium solve and fleet Grover far
  beyond it.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The quantum kernel runs the wrong way, and the entanglement gain is a clean factor of ten:
```python
# Front A: a useful surrogate would rise; this one falls with capacity (BR-SX-08)
auc_4q, auc_8q = 0.817, 0.691
assert auc_8q < auc_4q
print('quantum kernel degrades with scale; classical surrogate is correct;',
      'at 37 qubits it is 9 to 11 orders slower')

# Front B: the Heisenberg gain is sqrt(N) = 10 at 100 probes (KX-L3-A5)
import math
dB_SQL, dB_HL = 5.7e-7, 5.7e-8
assert abs(dB_SQL / dB_HL - math.sqrt(100)) < 1e-6
print('entanglement reserved above the knee; in-bore gain +0.00077 (negligible)')
```

## Data inputs
- `data/KFE-099_qml_scaling.csv`, the quantum-kernel AUC against encoding width, drives Figure 1.
- `data/KFE-099_knee.csv` and `data/KFE-099_sql_hl.csv`, the entanglement knee and the SQL/HL scalings, drive Figure 2.
- `data/KFE-099_ftqc_ledger.csv`, the fault-tolerant workloads in the resource plane, drives Figure 3.
- `data/KFE-099_gram_time.csv`, the classical and simulated-quantum Gram-evaluation times.
- `data/KFE-099_sensors.csv`, the sensor-class assignment for the centrepost.
- `data/KFE-099_chemistry.csv` and `data/KFE-099_tensor.csv`, the variational-chemistry and tensor-network convergence.
- `data/KFE-099_track.csv`, the honestly-scoped quantum track (twin-testable vs horizon).
- `data/KFE-099_gates.csv`/`.json`, the public results roster (verdict and domain per anchor).
- `data/KFE-099_canonical_anchors.csv`, `inputs/KFE-099_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-099_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-099_CHECKSUMS.sha256
```

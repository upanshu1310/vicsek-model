"""
Second density: v_a vs eta at rho = 1.
Uses the functions in sweep.py (keep both files in the same folder).
Run from a terminal:   caffeinate -i python sweep_rho1.py
"""
import time
import numpy as np
from sweep import sweep
import os

if __name__ == "__main__":
    RHO = 1.0
    ETAS = np.round(np.arange(0.0, 5.0 + 1e-9, 0.25), 4)       # 0, 0.25, ..., 5.0
    SETTINGS = {                 # N: (transient, window, n_seeds)
        400:  (2000, 10000, 2),
        1000: (3000, 10000, 2),
    }
    DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    os.makedirs(DATA_DIR, exist_ok=True)
    OUTFILE = os.path.join(DATA_DIR, "sweep_rho1.csv")

    t_start = time.time()
    sweep([400, 1000], ETAS, RHO, SETTINGS, OUTFILE)
    print(f"\nDone in {(time.time() - t_start) / 60:.1f} min. Results in {OUTFILE}", flush=True)

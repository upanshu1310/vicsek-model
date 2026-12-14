"""
v_a vs density at fixed box size L = 20 and fixed noise eta = 2.0.
Uses the functions in sweep.py (keep both files in the same folder).
Run from a terminal:   caffeinate -i python sweep_density.py
"""
import os
import time
from sweep import sweep_point, HEADER

L = 20.0
ETA = 2.0
RHOS = [0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0]
TRANSIENT, WINDOW, N_SEEDS = 3000, 10000, 3
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
os.makedirs(DATA_DIR, exist_ok=True)
OUTFILE = os.path.join(DATA_DIR, "sweep_density.csv")

if __name__ == "__main__":
    t_start = time.time()
    new_file = not os.path.exists(OUTFILE)
    with open(OUTFILE, "a") as f:
        if new_file:
            f.write(HEADER)
        for rho in RHOS:
            N = int(round(rho * L**2))          # rho * 400 is a whole number for every rho above
            t0 = time.time()
            Lb, m, e, sd = sweep_point(N, rho, ETA, TRANSIENT, WINDOW, N_SEEDS)
            dt = time.time() - t0
            f.write(f"{N},{Lb:.6f},{rho},{ETA:.4f},{m:.6f},{e:.6f},{sd:.6f},"
                    f"{N_SEEDS},{TRANSIENT},{WINDOW},0,{dt:.1f}\n")
            f.flush()
            print(f"rho={rho:5.2f}  N={N:5d}  va={m:.4f} +- {e:.4f}   ({dt:.1f} s)", flush=True)
    print(f"\nDone in {(time.time() - t_start) / 60:.1f} min. Results in {OUTFILE}", flush=True)
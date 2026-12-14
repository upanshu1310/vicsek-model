"""
Vicsek model: v_a vs eta sweep at fixed density.
Run from a terminal:   caffeinate -i python sweep.py
Results are appended to a CSV file, one row per (N, eta), written as soon as each point finishes.
"""
import os
import sys
import time
import numpy as np
from scipy.spatial import cKDTree

# ---- fixed model parameters (paper's units); identical to the notebook ----
R = 1.0      # interaction radius
V = 0.03     # speed (distance per step, dt = 1)


def box_from_density(N, rho):
    return np.sqrt(N / rho)


def initialise(N, L, rng):
    pos = rng.uniform(0.0, L, size=(N, 2))
    theta = rng.uniform(-np.pi, np.pi, size=N)
    return pos, theta


def order_param(theta):
    return np.hypot(np.mean(np.cos(theta)), np.mean(np.sin(theta)))


def step(pos, theta, L, eta, rng):
    N = len(theta)
    c, s = np.cos(theta), np.sin(theta)
    tree = cKDTree(pos, boxsize=L)
    pairs = tree.query_pairs(R, output_type='ndarray')
    i, j = pairs[:, 0], pairs[:, 1]
    C = c + np.bincount(i, weights=c[j], minlength=N) + np.bincount(j, weights=c[i], minlength=N)
    S = s + np.bincount(i, weights=s[j], minlength=N) + np.bincount(j, weights=s[i], minlength=N)
    theta_new = np.arctan2(S, C) + rng.uniform(-eta / 2, eta / 2, size=N)
    pos_new = pos + V * np.column_stack((np.cos(theta_new), np.sin(theta_new)))
    pos_new %= L
    pos_new[pos_new >= L] = 0.0
    return pos_new, theta_new


def run_va(N, L, eta, T, seed):
    """Return v_a(t) for t = 0..T (no trajectory storage, for speed)."""
    rng = np.random.default_rng(seed)
    pos, theta = initialise(N, L, rng)
    va = np.empty(T + 1)
    va[0] = order_param(theta)
    for t in range(1, T + 1):
        pos, theta = step(pos, theta, L, eta, rng)
        va[t] = order_param(theta)
    return va


# ---------------------------------------------------------------------------
HEADER = "N,L,rho,eta,va_mean,va_err,va_std,n_seeds,transient,window,seed_offset,runtime_s\n"


def sweep_point(N, rho, eta, transient, window, n_seeds, n_blocks=5, seed_offset=0):
    """
    Measure the steady-state v_a at one (N, eta).
    Each seed: discard `transient` steps, then split the next `window` steps into
    n_blocks blocks. va_mean / va_err = mean / standard error of all block means.
    va_std = typical size of the fluctuations of v_a(t) about its mean.
    """
    L = box_from_density(N, rho)
    block_means, all_va = [], []
    for k in range(n_seeds):
        seed = 100000 * N + int(round(1000 * eta)) * 10 + k + seed_offset
        va = run_va(N, L, eta, transient + window, seed)[transient + 1:]
        all_va.append(va)
        block_means.extend(b.mean() for b in np.array_split(va, n_blocks))
    block_means = np.array(block_means)
    va_mean = block_means.mean()
    va_err = block_means.std(ddof=1) / np.sqrt(len(block_means))
    va_std = np.concatenate(all_va).std()
    return L, va_mean, va_err, va_std


def sweep(Ns, etas, rho, settings, outfile, seed_offset=0):
    """
    Run every (N, eta) combination and APPEND one row per point to `outfile`.
    settings[N] = (transient, window, n_seeds)
    """
    new_file = not os.path.exists(outfile)
    with open(outfile, "a") as f:
        if new_file:
            f.write(HEADER)
        for N in Ns:
            transient, window, n_seeds = settings[N]
            for eta in etas:
                t0 = time.time()
                L, m, e, sd = sweep_point(N, rho, eta, transient, window, n_seeds,
                                          seed_offset=seed_offset)
                dt = time.time() - t0
                f.write(f"{N},{L:.6f},{rho},{eta:.4f},{m:.6f},{e:.6f},{sd:.6f},"
                        f"{n_seeds},{transient},{window},{seed_offset},{dt:.1f}\n")
                f.flush()
                print(f"N={N:5d}  eta={eta:5.2f}  va={m:.4f} +- {e:.4f}   ({dt:.1f} s)", flush=True)


if __name__ == "__main__":
    RHO = 4.0
    ETAS = np.round(np.arange(0.0, 5.0 + 1e-9, 0.25), 4)       # 0, 0.25, ..., 5.0
    SETTINGS = {                 # N: (transient, window, n_seeds)
        40:   (500, 10000, 3),
        100:  (500, 10000, 3),
        400:  (500, 10000, 3),
        4000: (2000, 8000, 1),
    }
    DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    os.makedirs(DATA_DIR, exist_ok=True)
    OUTFILE = os.path.join(DATA_DIR, "sweep_rho4.csv")

    t_start = time.time()
    sweep([40, 100, 400, 4000], ETAS, RHO, SETTINGS, OUTFILE)
    print(f"\nDone in {(time.time() - t_start) / 60:.1f} min. Results in {OUTFILE}", flush=True)
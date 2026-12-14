# Vicsek Model: Collective Alignment

Simulation of self-propelled particles that copy their neighbours' average heading, plus random noise. With no leader and only local information, the particles form a flock at low noise and lose order at high noise: a kinetic phase transition.

Computational Physics final project by Upanshu Lakhani, following T. Vicsek *et al.*, [Phys. Rev. Lett. **75**, 1226 (1995)](https://doi.org/10.1103/PhysRevLett.75.1226).

![Order parameter against noise](figures/va_vs_eta.png)

**Try it live in the browser:** [interactive p5.js version](https://editor.p5js.org/upanshulakhani/full/tRhPZ1_Pp), with a slider for the noise η.

## The model

N particles move at constant speed v in a periodic square box of side L. At every step, all at once, each particle:

1. finds every particle within distance r of it (itself included),
2. takes their average heading, `atan2(Σ sin θ, Σ cos θ)`,
3. adds a random kick, uniform in [−η/2, η/2],
4. moves a distance v along the new heading.

Order is measured by `v_a = |average of (cos θ, sin θ)|`: 1 when everyone moves together, about 0.886/√N when headings are random.

## Results

- v_a against noise η at density ρ = 4 for N = 40 to 4000, and at ρ = 1: the drop gets sharper as N grows.
- Lower density loses order at lower noise; at fixed noise, v_a rises with density.
- Checks against exact limits: η = 0 aligns every system; η = 2π reproduces the 0.886/√N floor.
- A rough estimate of the critical exponent β ≈ 0.54 (Vicsek et al.: 0.45 ± 0.07).

## Repository layout

| Path | Contents |
| --- | --- |
| `analysis.ipynb` | Main notebook: model, checks, snapshots, results, β fit, demo |
| `code/my_vicsek.py` | My own simple implementation (checks every pair; correct but slow) |
| `code/sweep.py` | v_a against noise at ρ = 4 (fast version, k-d tree neighbour search) |
| `code/sweep_rho1.py` | v_a against noise at ρ = 1 |
| `code/sweep_density.py` | v_a against density at L = 20, η = 2 |
| `code/vicsek_pseudocode.txt` | The whole program in plain words |
| `data/` | Sweep results (CSV) |
| `figures/` | All plots from the notebook |
| `p5_sketch/` | Source of the interactive browser version |
| `Vicsek_presentation.pdf` | Slides |

## How to run

Requires Python 3 with `numpy`, `scipy` and `matplotlib`.

```bash
python code/sweep.py           # about 30 min
python code/sweep_rho1.py      # about 15 min
python code/sweep_density.py   # about 6 min
```

Results are written to `data/`. Then open `analysis.ipynb` and run all cells.

## AI use

This project was done with help from Claude (Anthropic): explaining the physics, writing the optimised simulation and analysis code, and drafting the slides. I chose the scope, ran all simulations, checked the results, and wrote my own implementation (`code/my_vicsek.py`) and the p5.js sketch. The full declaration is at the top of `analysis.ipynb`.

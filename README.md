# Sparse Identification of Interaction Laws in Collective Dynamics

**Historical exploratory research — independent Python implementation by Nipuni de Silva.** This repository studies equation discovery and interaction-kernel identification using the established Sparse Identification of Nonlinear Dynamics (SINDy) method. It is separate from Nipuni's doctoral dissertation; no comparison with her doctoral nonparametric algorithms is claimed.

SINDy is due to **Steven L. Brunton, Joshua L. Proctor and J. Nathan Kutz**, [PNAS (2016), DOI:10.1073/pnas.1517384113](https://doi.org/10.1073/pnas.1517384113), [original preprint](https://arxiv.org/abs/1509.03580). This is a custom implementation using NumPy and SciPy, not a new SINDy algorithm or a PySINDy application.

## What the historical record supports

- Linear/cubic oscillator and Lorenz coefficient tables using analytic right-hand-side derivative targets.
- Interaction-structured polynomial recovery for the known kernel `phi(r) = 3.5 r^2 - 7.1`; stored coefficients recover the constant and quadratic terms to displayed precision.
- A saved Fourier coefficient selecting `sin(r)`, with decoder and rollout limitations.
- Approximate piecewise opinion kernels and qualitative trajectory comparisons; no independently measured forecasting or robustness benchmark.

![Stored polynomial-kernel fit](results/historical/polynomial-kernel-recovery.png)

The plot is an unchanged cached output from committed `Collective dynamics 3.ipynb`, cell 30/output 0 (zero-based), at `a465c9ff4b424459c8c5400f0285ecaa659c4dec`. It uses clean analytic derivative targets and a known polynomial candidate library. It is not a newly reproduced result.

## Repository guide

| Path                                                                         | Purpose                                                                                       |
| ---------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `Simulations.ipynb`                                                          | Controlled oscillator/Lorenz examples and scalar derivative-offset experiment                 |
| `Collective dynamics 1.ipynb`                                                | Direct full-state polynomial fit                                                              |
| `Collective dynamics 2.ipynb`–`Collective dynamics 8.ipynb`                  | Versioned interaction-kernel investigations; see the historical inventory                     |
| `feature_library.py`, `collective_dynamics_feature_library.py`               | General polynomial and interaction-summed polynomial/Fourier/B-spline candidate construction  |
| `optimizations.py`                                                           | Initial least squares, coefficient thresholding and ten active-set refits                     |
| `rIJAndDGenerator.py`, `opinionDynamics.py`, `sindy_ode_approx_generator.py` | Pairwise displacements and reference/learned ODE assembly                                     |
| `differentiation.py`                                                         | Forward-difference helper; not used by the audited saved pipelines                            |
| `main.py`                                                                    | Comment-only scaffold; not an experiment entry point                                          |
| [docs/METHODS.md](docs/METHODS.md)                                           | Mathematical formulation and implementation boundaries                                        |
| [docs/HISTORICAL_RESULTS.md](docs/HISTORICAL_RESULTS.md)                     | Separate configurations, cached findings and failures                                         |
| [docs/LIMITATIONS.md](docs/LIMITATIONS.md)                                   | Source/output drift, decoder bugs and unsupported claims                                      |
| [docs/REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md)                           | Inspection-first setup, missing initial conditions and execution limits                       |
| [docs/ATTRIBUTION.md](docs/ATTRIBUTION.md)                                   | Implementation, method and presentation credit                                                |
| `results/historical/`                                                        | Two unchanged committed notebook outputs with [exact provenance](docs/figure-provenance.json) |

## Presentation context

The RAPS 2024 deck qualitatively contrasts sparse and nonparametric interaction learning. Its comments on computational cost and observation requirements are not a quantitative benchmark. See [presentation context](docs/PRESENTATION_CONTEXT.md) for the specific slides, credit and date limitations.

## Execution status

The original eight Python modules and nine notebooks are preserved byte-for-byte. This release adds documentation and curated cached outputs; it does not repair or rerun the historical models. **A clean clone is not an independently reproduced computational result.** Missing initial-condition arrays and source/output inconsistencies prevent a reliable run-all workflow. Read [reproducibility](docs/REPRODUCIBILITY.md) before executing notebooks. Dependencies are an import inventory, not a tested lockfile; nothing was installed or simulated for this release.

Tracked generated bytecode and IDE metadata were removed from the current tree; their old history was not rewritten. Uncommitted local notebook variants were not merged into this public record. No external data, third-party instructional files or presentation decks were added. No blanket software license or new reuse permission is asserted.

Portfolio: [qualified historical case study](https://nipunidesilva.github.io/projects/sparse-identification-nonlinear-dynamics/).

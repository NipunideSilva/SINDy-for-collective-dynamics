# Scientific and implementation limitations

1. Committed notebooks 2–5 omit an explicit polynomial-library flag required by the current helper while retaining nonempty cached libraries. Notebook 6 caches 13 mixed columns, while the inspected Fourier helper creates eight. Cached figures do not establish current run-all success.
2. The historical Fourier decoder evaluates coefficients as polynomial powers. Later local code also has harmonic-label and pairwise-matrix reduction issues. A selected sine coefficient does not validate general trajectory recovery.
3. Most targets are analytic derivatives. The scalar random-offset example is not iid observation noise. No noisy-data identification claim, filtering validation or robustness curve is supported.
4. Same-initial-condition reconstructions and unequal-initial-condition overlays are not held-out forecasts. Qualitative opinion comparisons lack retained seeds, test metrics and uncertainty analysis.
5. Notebook 8's B-spline heading describes no active B-spline fit. Threshold zero in a later local variant is dense least squares. A later notebook 7 empty-library failure remains a failure.
6. High-degree unnormalized monomials, limited distance support, duplicate/self pairs and unrecorded seeds affect conditioning and extrapolation. Solver status and shared evaluation times need verification before reuse; adaptive sample counts alone do not establish failure.
7. No Lennard–Jones SINDy artifact, doctoral-method comparison, sample-efficiency result, speedup or novel mechanism-selection algorithm was verified. Presentation background and future work are not completed experiments.

Original numerical files have not been silently corrected. Repairs and any reproducibility run require a separately versioned computational record; no new experiment was performed for this documentation release.

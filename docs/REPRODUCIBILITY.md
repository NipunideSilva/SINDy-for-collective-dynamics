# Environment and reproducibility

The historical environment was not archived. Python 2.7 notebook metadata is stale and does not specify a supported runtime. `environments/requirements.txt` records imports only; it is not a tested lockfile. Existing local package availability (NumPy 1.26.4, SciPy 1.12.0, Matplotlib 3.8.3) is not proof that these versions reproduce cached outputs. No dependency was installed for this release.

Inspect documentation and cached notebooks first. A future isolated environment would require Python 3, NumPy/SciPy/Matplotlib and optional Jupyter/IPython support; resolve and record actual versions before execution. Do not run every notebook blindly or write over historical outputs.

The notebooks expect synthetic initial-condition files `data/u0_2.npy` and `data/u0_7.npy`, absent from the public commit. No trajectory dataset is distributed. Retained local arrays have shapes (2,2000) and (7,2000), but their seeds and complete generation provenance were not archived. No new or replacement arrays were generated or added. Missing arrays and the library/decoder inconsistencies in [LIMITATIONS.md](LIMITATIONS.md) prevent a verified clean-clone reproduction.

Suggested inspection order: Simulations, Collective dynamics 1, then the versioned kernel experiments 2–8 alongside [HISTORICAL_RESULTS.md](HISTORICAL_RESULTS.md). `main.py` is not a run command. A future repair must make library flags explicit, validate Fourier label/shape decoding and preserve reference/learned initial conditions and times before claiming reproduction. Save new outputs separately, recording source hash, environment, seeds, solver status and evaluation split. This release does not claim those checks have been performed.

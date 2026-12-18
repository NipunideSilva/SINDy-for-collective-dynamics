# Historical results — cached, not rerun

The selected public scientific record is the committed notebook content at `a465c9ff4b424459c8c5400f0285ecaa659c4dec`, unchanged by the later README-only `de83615` commit. Notebook code and cached outputs can disagree. Later uncommitted local results are a separate record and are not published here.

| Record                                | Stored result                                                            | Interpretation boundary                                                                                  |
| ------------------------------------- | ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------- |
| Simulations: linear/cubic oscillators | Expected polynomial coefficient support in saved tables                  | Exact analytic derivatives; no held-out trajectory benchmark                                             |
| Simulations: Lorenz                   | Expected `-10x+10y`, `28x-y-xz`, `xy-(8/3)z` support                     | Controlled simulated record; no independent forecast metric                                              |
| Simulations: offset variant           | Spurious intercept after one broadcast random scalar                     | Scalar derivative offset, not iid measurement noise                                                      |
| Collective 1                          | Direct polynomial full-state fit                                         | Training-derivative integration is not autonomous forecasting; final Euler column uncomputed             |
| Collective 2                          | Piecewise opinion-kernel polynomial fit                                  | Cached library/current-call mismatch and test-initial-condition limitations                              |
| Collective 3                          | `c0=-7.099999999999996`, `c2=3.500000000000001`; others zero             | Degree 10, threshold .025; known kernel and analytic derivatives                                         |
| Collective 4                          | `c0=-7.100000000000021`, `c2=3.5`; trajectory overlay                    | Two training realizations; same-initial-condition reconstruction                                         |
| Collective 5                          | Finite polynomial approximates sine locally, grows outside sampled range | Not exact global sine recovery                                                                           |
| Collective 6                          | Saved `sin(1x)=1`, other coefficients zero                               | Cached 13-column library differs from current helper; Fourier decoder invalidates general rollout claims |
| Collective 7                          | Cached degree-five opinion approximation                                 | A later local variant stops with an empty-library error; that failure is not a success                   |
| Collective 8                          | Polynomial opinion approximation and qualitative trajectories            | Committed N=2/M=20/threshold .005; not a B-spline result; no stored test metrics                         |

No aggregate error distribution, timing/memory benchmark, repeated-seed study or verified superiority is available. Original outputs are preserved, including unsuccessful experiments. Git commits in May–July 2024 establish upload history, not the complete research period. The exact research period/guidance and RAPS deck date/version are not newly assigned.

See [RAPS presentation context](PRESENTATION_CONTEXT.md) for the qualitative comparison and its limits.

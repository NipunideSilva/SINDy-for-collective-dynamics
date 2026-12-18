# Established method and interaction structure

For state samples X and derivative targets D, SINDy fits `D ≈ Theta(X) Xi`. This implementation initializes with NumPy least squares, sets coefficients with magnitude below a chosen threshold to zero, and refits active columns for ten passes. The cutoff is not an L1/ridge penalty; threshold zero performs dense least squares. No automatic threshold optimization or feature normalization is implemented.

For one-dimensional interacting agents:

    dx_i/dt = (1/N) sum_j phi(|x_j-x_i|) (x_j-x_i),
    phi(r) ≈ sum_k c_k g_k(r),
    A[(m,i,l),k] = (1/N) sum_j g_k(|x_j^m(t_l)-x_i^m(t_l)|) (x_j^m(t_l)-x_i^m(t_l)).

Features and targets flatten in agent-major/time-within-agent order. Candidate construction includes polynomial and Fourier functions. Recursive B-spline construction exists, but reviewed saved notebooks do not invoke `bspline=True`; no successful B-spline result is inferred from notebook headings.

Derivative targets predominantly use the known analytic vector field. A forward-difference helper exists but was not invoked in the inspected pipelines. Noise filtering, cross-validation, mechanism-family comparison and measurement-noise robustness are not established here. Credit the SINDy framework to Brunton, Proctor and Kutz (2016); NumPy performs the numerical least-squares solves.

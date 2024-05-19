import numpy as np
from scipy.integrate import solve_ivp

def lorentz_ode(t, x, lorentz_para):

    dxdt = lorentz_para[0] * ( x[1] - x[0])
    dydt = x[0] * (lorentz_para[2] - x[2] ) - x[1]
    dzdt = x[0] * x[1] - lorentz_para[1] * x[2]

    return [dxdt, dydt, dzdt]



lorentz_para =  np.array([10, 28, 8/3]) #Lorenz's parameters (chaotic)
n =  3

x0=np.array([-8, 8, 27])  # Initial condition
tspan = [.01, 50]
teval=np.arange(.01,50.01,.01)
# Options
rtol = 1e-12
atol = 1e-12 * np.ones(n)

# Solve the ODE
solution = solve_ivp(fun=lorentz_ode, t_span=tspan, y0=x0, t_eval=teval, args=(lorentz_para,), rtol=rtol, atol=atol)

t = solution.t
x = solution.y


# derivatives

dx= np.zeros((x.shape))
dx[0, :] = lorentz_para[0] * ( x[1, :] - x[0, :])
dx[1, :] = x[0, :] * (lorentz_para[2] - x[2, :] ) - x[1, :]
dx[2, :] = x[0, :] * x[1, :] - lorentz_para[1] * x[2, :]



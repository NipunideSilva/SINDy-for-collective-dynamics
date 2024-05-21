import numpy as np
from matplotlib import pyplot as plt
from scipy.integrate import solve_ivp
class Lorentz:
    def __init__(self, noise=None, noise_derivative=False, noise_state=False):

        self.x = None
        self.t = None

        self.lorentz_para = np.array([28, 10, 8 / 3])  # Lorenz's parameters (chaotic)
        self.n = 3

        self.x0 = np.array([-8, 7, 28])  # Initial condition

        dt = 0.001
        self.tspan = [0, 100]
        self.teval = np.arange(self.tspan[0], self.tspan[1] + dt, dt)
        # Options
        self.rtol = 1e-12
        self.atol = 1e-12 * np.ones(self.n)

        self.lorentz_sol()



    @staticmethod
    def lorentz_ode(t, x, lorentz_para):

        dxdt = lorentz_para[1] * ( x[1] - x[0])
        dydt = x[0] * (lorentz_para[0] - x[2] ) - x[1]
        dzdt = x[0] * x[1] - lorentz_para[2] * x[2]

        return [dxdt, dydt, dzdt]

    def lorentz_sol(self):
        # Solve the ODE
        solution = solve_ivp(fun=self.lorentz_ode, t_span=self.tspan, y0=self.x0, t_eval=self.teval, args=(self.lorentz_para,), rtol=self.rtol, atol=self.atol)

        self.t = solution.t
        self.x = solution.y



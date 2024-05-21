import numpy as np


class Differentiations:

    def __init__(self, x, dt, type=0, ):
        """

        :param x: size (# dim, # time steps)
        :param dt: time step size
        :param type:
        """

        if type == 0:
            self.dx = self.finite_difference_approximation(x, dt)

    @staticmethod
    def finite_difference_approximation(x, dt):
        # derivatives
        dxdt = (x[:, 1:] - x[:, :-1])/dt

        return dxdt

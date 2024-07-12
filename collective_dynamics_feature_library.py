import numpy as np
import itertools


class FeatureLibrary:
    def __init__(self, Rij, N, polyorder, bspline=False, fourier=False, polynomials= False):
        """

        :param Rij: distance matrix with size (l_time_steps, n_agents, n_agents)
        :param polyorder: maximum degree for nonlinear polynomial basis
        """

        self.feature_library_list = {}  # each feature (l_time_steps, n_agents, n_agents)
        self.theta_index = 0
        self.N = N
        if bspline:
            self.bspline_generator( R=np.abs(Rij), n_sub=100, polyorder=polyorder)
        if polynomials:
            self.xpn_generator(polyorder, np.abs(Rij))
        if fourier:
            self.sin_cos_n_generator(polyorder, np.abs(Rij))

        # (l_time_steps x n_agents, no of candidate functions)
        self.augmented_x = np.zeros((Rij.shape[0] * Rij.shape[1], self.theta_index))
        self.generate_augmented_x(Rij)

    def xpn_generator(self, polyorder, x):
        for degree in range(polyorder+1):
            self.feature_library_list[f"d{degree}"] = x ** degree
            self.theta_index += 1

    def sin_cos_n_generator(self, polyorder, x):

        for i in range(polyorder):
            self.feature_library_list[f'sin({i + 1}x)'] = np.sin((i + 1) * x)
            self.feature_library_list[f'cos({i + 1}x)'] = np.cos((i + 1) * x)
            self.theta_index += 2

        # setup the knots for constructing basis (knots: a = x_1 < x_2 < \cdots < x_K = b)
        # Clamped B-spline

    def set_up_knots_B_spline(self, x_min, x_max, deg, n):
        basic_knots = np.linspace(x_min, x_max, n - deg + 1)
        knots = np.append(x_min * np.ones(deg), basic_knots)  # adding paddings
        knots = np.append(knots, x_max * np.ones(deg))
        return knots

        # Define a single basis function based on degree and its own subinterval
        # Clamped B-spline, defined recursively

    def basis_func_B_spline(self, x, eta, deg, knots):
        psi = np.zeros_like(x) # txnxn
        if deg == 0:
            if knots[eta] != knots[eta + 1]:
                if knots[eta + 1] == knots[-1]:
                    ind = (x >= knots[eta]) & (x <= knots[eta + 1])
                else:
                    ind = (x >= knots[eta]) & (x < knots[eta + 1])
                psi[ind] = 1.0
        else:
            if knots[eta] == knots[eta + deg + 1]:
                # do thing, since psi is already 0
                a = 0
            elif (knots[eta] < knots[eta + deg]) & (knots[eta + 1] == knots[eta + deg + 1]):
                psi = (x - knots[eta]) / (knots[eta + deg] - knots[eta]) * self.basis_func_B_spline(x, eta, deg - 1,
                                                                                                    knots)
            elif (knots[eta] == knots[eta + deg]) & (knots[eta + 1] < knots[eta + deg + 1]):
                psi = (knots[eta + deg + 1] - x) / (
                        knots[eta + deg + 1] - knots[eta + 1]) * self.basis_func_B_spline(x,
                                                                                          eta + 1,
                                                                                          deg - 1,
                                                                                          knots)
            else:
                psi = (x - knots[eta]) / (knots[eta + deg] - knots[eta]) * self.basis_func_B_spline(x, eta, deg - 1,
                                                                                                    knots) + \
                      (knots[eta + deg + 1] - x) / (
                              knots[eta + deg + 1] - knots[eta + 1]) * self.basis_func_B_spline(x,
                                                                                                eta + 1,
                                                                                                deg - 1,
                                                                                                knots)
        return psi

    def bspline_generator(self, R, n_sub, polyorder):
        """
        Inputs:
        polyorder (int) : maximum degree of basis polynomial
        n_sub (int) : number of sub intervals in [0, R]
        R (float) : ||R||


        Output:

        """
        # this is the estimated n
        n_est = n_sub  # int(np.round(np.power(M / np.log(M), rate)))
        # define the maximum degree for the polynomials on each sub-interval
        p_max = polyorder  # go over 5, at least keep it under 10
        if n_est < p_max - 1:
            n = p_max
        else:
            n = n_est

        R_max = np.amax(np.abs(R))
        theKnots1 = self.set_up_knots_B_spline(0, R_max, p_max, n)
        for i in range(n):
            self.feature_library_list[f"bspline_{i}"] = self.basis_func_B_spline(x=R, eta=i, deg=p_max, knots=theKnots1)
            self.theta_index += 1

            # b_spline_basis.append(
            #     lambda x, eta=i, deg=p_max, knots=theKnots1: self.basis_func_B_spline(x, eta, deg, knots))

    def generate_augmented_x(self, Rij):
        
        fun_eval = list(self.feature_library_list.values())

        for i in range(self.theta_index):
            x = (1 / self.N) * np.sum(fun_eval[i]*Rij, axis=2)  # (l_time_steps, n_agents)
            x = x.T.ravel()  # stack by data of all  the l time steps of each agent (l_time_steps x n_agents, )
            self.augmented_x[:, i] = x[:]

import numpy as np
import itertools


class FeatureLibrary:
    def __init__(self, Rij, N, polyorder, fourier=False):
        """

        :param Rij: distance matrix with size (l_time_steps, n_agents, n_agents)
        :param polyorder: maximum degree for nonlinear polynomial basis
        """

        self.feature_library_list = {}  # each feature (l_time_steps, n_agents, n_agents)
        self.theta_index = 0
        self.N = N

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

    def generate_augmented_x(self, Rij):
        
        fun_eval = list(self.feature_library_list.values())

        for i in range(self.theta_index):
            x = (1 / self.N) * np.sum(fun_eval[i]*Rij, axis=2)  # (l_time_steps, n_agents)
            x = x.T.ravel()  # stack by data of all  the l time steps of each agent (l_time_steps x n_agents, )
            self.augmented_x[:, i] = x[:]

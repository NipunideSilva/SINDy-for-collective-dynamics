import numpy as np
import matplotlib.pyplot as plt


class R_ijAndDGenerator:
    def __init__(self, N, X):
        """

        :param T: end time of the simulation
        :param N: # of agents
        :param L: # of time steps
        :param X: positions of the agents at each time step [# agents, # time steps]
        """
        self.N = N
        self.L = X.shape[1]
        # Time steps

        # Each agent positions at these time steps
        self.X = X

    def distanceMatrix(self):
        """
        Calculate the distance between agents at each time step .
        R_ij: distance between agents at l th time step.
        :return: R_tij a list of distance matrices , each index represent corresponding time step.
        """
        R_tij = []

        for l in range(self.L):
            X_t = self.X[:, l]
            R_ij = np.tile(X_t, (self.N, 1)) - np.tile(X_t, (self.N, 1)).transpose()
            # R_ij = np.tile(X_t, (self.N, 1)) - np.ones((self.N, self.N)) * np.reshape(X_t, (-1, 1))
            R_tij.append(R_ij)
        # print(R_tij[0])

        return R_tij


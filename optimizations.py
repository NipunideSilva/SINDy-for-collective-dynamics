import numpy as np


class SparsifyDynamics:
    def __init__(self, Theta, dXdt, l, n, base_set_names):
        """

        :param Theta: augmented library of functions evaluated at data X; size(# of time steps, # of basis)
        :param dXdt: derivative of data X; size( # time steps, # of dimensions)
        :param l: Regularize parameter (0, 1) , lambda is our sparsification knob.
        :param n: # of state dimension
        """
        # initialguess: Least - squares
        # Solve the linear system Theta * Xi = dXdt
        self.Xi,_,_,_ = np.linalg.lstsq(Theta, dXdt, rcond=None)
        self.find_sparced_X(l=l, n=n, dXdt=dXdt, Theta=Theta)
        self.sparse_theta = np.hstack((np.array(base_set_names).reshape(-1,1), self.Xi))

    def find_sparced_X(self, l, n, dXdt, Theta):
        for k in range(10):
            smallinds = (np.abs(self.Xi) < l)  # find small coefficients
            self.Xi[smallinds] = 0  # and threshold

            for ind in range(n):
                biginds = ~smallinds[:, ind]
                # Regress dynamics onto remaining terms to find sparse Xi
                self.Xi[biginds, ind],_,_,_ = np.linalg.lstsq(Theta[:, biginds], dXdt[:, ind], rcond=None)

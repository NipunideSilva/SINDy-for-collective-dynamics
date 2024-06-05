import numpy as np
from scipy.integrate import solve_ivp


class OpinionDynamics:
    def __init__(self, L=200, T=10, N=3, u0=None, coeff_set=None):
        """
        This class generates the data2 for opinion Dynamics
        using opinion dynamics kernel and ODE given in the reference.
        :param L:  # number of time steps
        :param T:  # end time
        :param N:  # number of agents

        0: initial conditions for N agents sampling from uniform distribution
        t_eval: time at which to evaluate the system


        output: [t, x] where x is the space vector all the agents at the time t with size [#agents, #time steps]
        """

        self.L = L  # number of time steps
        self.T = T  # end time
        self.N = N  # number of agents

        if u0 is not None:
            self.u0 = np.array(u0)
        else:
            self.u0 = np.random.uniform(0, 10, self.N)  # initial conditions

        self.t_eval = np.linspace(0, self.T, self.L)
        self.dt = self.t_eval[1] - self.t_eval[0]
        [self.t, self.y] = self.solve_ode()

        if coeff_set is not None:
            [self.t, self.y] = self.solve_ode_approx(coeff_set)



    # def opinion_dynamics_kernal(r):
    #     if r >= 1:
    #         return 0
    #     elif 1 / np.sqrt(2) <= r < 1:
    #         return 0.1
    #     elif 1 / np.sqrt(2) > r >= 0:
    #         return 1
    @staticmethod
    def opinion_dynamics_kernel_matrix(r):
        """
        :param r: Rij matrix where records distance between two agents at the time t
        :return: opinion dynamics kernel evaluations at every ij element of the Rij matrix
        """
        result_matrix = np.zeros_like(r, dtype=float)  # Initialize an empty matrix with the same shape as r

        # Apply conditions element-wise to the matrix
        result_matrix[(r >= 1)] = 0
        result_matrix[(1 / np.sqrt(2) <= r) & (r < 1)] = 0.1
        result_matrix[(1 / np.sqrt(2) > r) & (r >= 0)] = 1
        # result_matrix[(3 > r) & (r >= 0)] = 1

        return result_matrix

    @staticmethod
    def approx_opinion_dynamics_ode(t, x, N, coeff_set):

        r = np.tile(x, (N, 1)) - np.tile(x, (N, 1)).transpose()
        phi_approx = np.zeros(r.shape)

        for i, coef in enumerate(coeff_set):
            phi_approx += coef * (np.abs(r) ** i)

        dxdt = (1 / N) * np.sum(phi_approx * r, axis=-1)
        return dxdt

    @staticmethod
    def opinion_dynamics_ode(t, x, N, opinion_dynamics_matrix):
        """
        This function evaluate the opinion dynamics ode using interaction kernal model in the paper
        $\dot{x}_i =  \frac{1}{N} \Sum_{i' =1}^{N} \Phi (|| x_{i'}(t) - x_{i}(t) ||)( x_{i'}(t) - x_{i}(t) )$


        :param t: time
        :param x: location of every agent at time t with size [# of agents]
        :param N: # of agents in the system
        :param opinion_dynamics_matrix: definition of the opinion dynamics when given distance between two agents
        :return: dxdt deerivative value for given x and t
        """
        # R_ij = np.tile(x, (N, 1)) - np.ones((N, N)) * np.reshape(x, (-1, 1))
        R_ij = np.tile(x, (N, 1)) - np.tile(x, (N, 1)).transpose()
        dxdt = (1 / N) * np.sum(opinion_dynamics_matrix(np.abs(R_ij)) * R_ij, axis=-1)

        return dxdt

    def opinion_dynamics_ode_for_t_steps(self, t, x):
        """
        This function evaluate the opinion dynamics ode using interaction kernal model in the paper
        $\dot{x}_i =  \frac{1}{N} \Sum_{i' =1}^{N} \Phi (|| x_{i'}(t) - x_{i}(t) ||)( x_{i'}(t) - x_{i}(t) )$


        :param t: time
        :param x: location of every agent at time t with size [# of agents, # time steps
        :param opinion_dynamics_matrix: definition of the opinion dynamics when given distance between two agents
        :return: dxdt deerivative value for given x and t
        """

        t_steps = x.shape[1]
        N = x.shape[0]
        # Reshape x to (N, 1, 200) and (1, N, 200) for broadcasting
        x_i = np.reshape(x, (N, 1, t_steps))
        x_j = np.reshape(x, (1, N, t_steps))

        # Subtract x_j from x_i to get R_ij with shape (N, N, t_steps)
        R_ij = x_i - x_j

        # Compute the absolute differences
        abs_R_ij = np.abs(R_ij)

        # Compute the interaction matrix using the opinion dynamics kernel matrix
        interaction_matrix = self.opinion_dynamics_kernel_matrix(abs_R_ij)

        # Compute dxdt
        dxdt = (1 / N) * np.sum(interaction_matrix * R_ij, axis=1)

        return dxdt

    def solve_ode(self):
        """
        Solve the system of ODEs
        :return: [t, x] where x is the space vector all the agents at the time t with size [#agents, #time steps]
        """
        sol = solve_ivp(self.opinion_dynamics_ode, t_span=(0, self.T), y0=self.u0, t_eval=self.t_eval,
                        args=(self.N, self.opinion_dynamics_kernel_matrix))

        return [sol.t, sol.y]

    def solve_ode_approx(self, coeff_set):
        """
        Solve the system of ODEs
        :return: [t, x] where x is the space vector all the agents at the time t with size [#agents, #time steps]
        """
        sol = solve_ivp(self.approx_opinion_dynamics_ode, t_span=(0, self.T), y0=self.u0,
                        args=(self.N, coeff_set))

        return [sol.t, sol.y]


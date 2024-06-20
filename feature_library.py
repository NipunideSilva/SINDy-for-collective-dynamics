import numpy as np
import itertools


class FeatureLibrary:
    def __init__(self, x, polyorder):
        """

        :param x: data matrix with size (n_time_steps, n_dimensions)
        :param polyorder: maximum degree for nonlinear polynomial basis
        """

        self.theta_index = 0

        self.augmented_x = np.zeros((x.shape[0], 1))
        self.base_set = []
        self.base_set_names = []

        self.mapping = {
            0: '1 '
        }

        if polyorder:
            self.xpn_generator(polyorder, x)

    def xpn_generator(self, polyorder, x):
        # Define the set
        no_of_dim = x.shape[1] + 1
        no_of_time_steps = x.shape[0]
        elements = np.arange(no_of_dim)
        for indx, element in enumerate(elements):
            if indx == 0:
                continue
            self.mapping[element] = f'd{indx} '
        x_with_1 = np.hstack((np.ones((no_of_time_steps, 1)), x))  # (time steps, dim+1)

        # Generate all combinations with repetition allowed
        combinations = list(itertools.combinations_with_replacement(elements, polyorder))

        # Print the combinations
        for combo in combinations:
            self.base_set.append(combo)
            self.base_set_names.append(''.join(self.mapping[val] for val in combo))
            base_values = np.ones(no_of_time_steps)

            for i in combo:
                base_values = base_values * x_with_1[:, i]

            if np.array_equal(self.augmented_x, np.zeros((x.shape[0], 1))):
                self.augmented_x = base_values.reshape(-1, 1)
            else:
                self.augmented_x = np.hstack((self.augmented_x, base_values.reshape(-1, 1)))

            self.theta_index += 1

    def sin_cos_n_generator(self, polyorder, x):

        for i in range(polyorder):
            self.augmented_x = np.hstack((self.augmented_x, np.sin((i + 1) * x).reshape(-1, 1)))
            self.base_set.append(f'sin({i + 1}x)')
            self.theta_index += 1

            self.augmented_x = np.hstack((self.augmented_x, np.cos((i + 1) * x).reshape(-1, 1)))
            self.base_set.append(f'cos({i + 1}x)')
            self.theta_index += 1

        # ----------------------------------------------------------------------------------------------------#




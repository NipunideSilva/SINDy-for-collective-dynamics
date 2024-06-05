import numpy as np


class SindyOdeApproxGenerator:
    def __init__(self, sparse_theta):
        """

        :param sparse_theta:  A string matrix containing the coefficients of the non-linear functions describe in the
                            first column in the matrix.

        """

        self.ode_func = self.get_ode_approx(sparse_theta)

    @staticmethod
    def create_lambda_functions(fun_variable_list, coeff_set, variables):
        multiplication_str = ""

        if coeff_set.size ==0:
            lambda_str = f"lambda {', '.join(variables)}: 0"

        else:
            for variable_set, coef in zip(fun_variable_list, coeff_set):

                part_str = " * ".join(f"({var} if '{var}' != '1' else 1)" for var in variable_set)
                multiplication_str += f"{coef} * {part_str} + "
                # Create the 2nd part of the string "d1 * d2 " as (d1 if 'd1' != '1' else 1) * (d2 if 'd2' != '1' else 1)'.

            lambda_str = f"lambda {', '.join(variables)}: {multiplication_str[:-3]}"  # Remove the last " + "
            # concatenate strings : 'lambda d1, d2: (d1 if 'd1' != '1' else 1) * (d2 if 'd2' != '1'
            # else 1)'.
        return eval(lambda_str)

    @staticmethod
    def create_lambda_functions_notation(fun_variable_list, coeff_set):
        multiplication_str = ""
        if coeff_set.size ==0 :
            return "0"
        else:
            for variable_set, coeff in zip(fun_variable_list, coeff_set):
                multiplication_str += "".join(str(coeff) + " * ")
                multiplication_str += " * ".join(["{}".format(var, var) for var in variable_set])
                multiplication_str += " + "
            return multiplication_str[:-3]

    def get_ode_approx(self, sparse_theta):
        ode_approx = {}
        fun_variable_list = [s.split() for s in sparse_theta[:, 0]]  # [['d1', 'd1'], ['d2', 'd2']]
        coeff_list = sparse_theta[:, 1:].astype(np.float64)

        variables = set()
        for variable_set in fun_variable_list:
            variables.update(item for item in variable_set if item != '1')# get unique axis labels and exclude 1

        for col_index in range(coeff_list.shape[1]):
            filtered_fun_list = [fun for fun, coef in zip(fun_variable_list, coeff_list[:, col_index]) if coef != 0]
            filtered_coeff_list = coeff_list[coeff_list[:, col_index] != 0, col_index]

            lambda_function = self.create_lambda_functions(filtered_fun_list,
                                                           filtered_coeff_list, variables)
            lambda_functions_notation = self.create_lambda_functions_notation(filtered_fun_list,
                                                                              filtered_coeff_list)

            ode_approx[col_index] = [lambda_function, lambda_functions_notation]

        return ode_approx

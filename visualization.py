import numpy as np
import matplotlib.pyplot as plt




def ode_solution_visualization(x):

    # Create a figure
    ax= plt.figure().add_subplot(111, projection='3d')


    # Plot the surface
    ax.plot(x[0, :], x[1, :], x[2, :])

    # Set labels
    ax.set_xlabel('X axis')
    ax.set_ylabel('Y axis')
    ax.set_zlabel('Z axis')

    # Set title
    ax.set_title('Lorentz')

    # Show plot
    plt.show()

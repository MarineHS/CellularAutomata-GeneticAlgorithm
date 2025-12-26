import numpy as np
import numpy.random as random
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D
import argparse
from model import *

matrix_size = (10, 15)

def main2D(matrix_size, time=100):
    """
    Creates a matrix, updates it according to a specific set of rules and returns a 2D animation

    Parameters:
        matrix_size (tuple of ints): Dimensions (rows, columns) of the matrix
        time (int optional): Number of frames / updates. Default is 100.


    Returns:
        matplotlib.animation.FuncAnimation: The animation object representing the movement of a fluid
    """
    matrix_density, matrix_direction = initialisation(matrix_size)

    # Create the figure and display the initial state
    fig, ax = plt.subplots()
    ax.set_axis_off()
    im = ax.imshow(matrix_density, interpolation='nearest', cmap='Blues', vmin=0, vmax=10)

    # Define the function to update the matrix for each frame
    def animate(frame):
        nonlocal matrix_density
        matrix_density = transition_func(matrix_density, matrix_direction)
        im.set_data(matrix_density)
        return [im]
    
    # Create the animation object
    anim = FuncAnimation(
        fig,
        animate,
        frames = time,
        blit=True,
    )

    plt.show()
    return anim

def main3D(matrix_size, time=100):
    """
    Creates a matrix, updates it according to a specific set of rules and returns a 3D plot every 10 steps

    Parameters:
        matrix_size (tuple of ints): Dimensions (rows, columns) of the matrix
        time (int optional): Number of steps / updates. Default is 100.

    Returns:
        matplotlib.surface_plot: A snapshot of the fluid movements
    """
    matrix_density, matrix_direction = initialisation(matrix_size)

    # Create the figure and display the initial state
    X = [ i for i in range(0, matrix_size[0])]    
    Y = [i for i in range (0, matrix_size[1])]
    X, Y = np.meshgrid(X, Y)
    Z = matrix_density[X,Y]
    fig = plt.figure()
    ax = fig.add_subplot(projection='3d')
    ax.view_init(elev=30, azim=45)
    im = ax.plot_surface(X, Y, Z, cmap="Blues")

    # Update density matrix
    for i in range(1, time+1):
        matrix_density = transition_func(matrix_density, matrix_direction)
        if i % 10 == 0:
            X = [ i for i in range(0, matrix_size[0])]    
            Y = [i for i in range (0, matrix_size[1])]
            X, Y = np.meshgrid(X, Y)
            Z = matrix_density[X,Y]
            fig = plt.figure()
            ax = fig.add_subplot(projection='3d')
            ax.view_init(elev=30, azim=45)
            im = ax.plot_surface(X, Y, Z, cmap="Blues")
            plt.title(f'Time = {i}')

    plt.show()

if __name__ == "__main__":

    parser = argparse.ArgumentParser(description='Run Fluids Dynamic model')
    parser.add_argument("-s", "--size", nargs=2, type=int, help="Size (row, column) of the initial matrix")

    parser.add_argument("--time", type=int, default=100, help="Number of frames / updates. Default is 100")
    parser.add_argument('--type', type=str, choices=['2D', '3D'], required=True, help='Select the type of plot : 2D animation or 3D snapshot')
    args = parser.parse_args()

    if args.type == "2D":
        main2D(args.size, args.time)
    elif args.type == "3D":
        main3D(args.size, args.time)
# module for helper functions
import numpy as np
from settings.settings import INITIAL_SPILL_LOCATION

def calc_triangle_area(coordinates:list):
    a = np.array(coordinates)
    print(a)
    a = np.hstack((a, np.ones((3,1))))

    # calculate the determinant
    determinant = np.linalg.det(a)

    return 0.5 * abs(determinant)


# Pseudo code - need to be implemented with correct attributes
def flux_function(Cell_index1, Cell_index2, nu, v):
    dot = np.dot(nu, v)
    if dot > 0:
        return Cell_index1.oil * dot
    return Cell_index2.oil * dot

# Pythagorian length of a vector
def length(x, y):
    V = np.array([x, y])
    return np.linalg.norm(V)

# function to calculate initial spread of spill
def spill(x, y):
    x_star = np.array(INITIAL_SPILL_LOCATION)
    x = np.array((x, y))
    x, y = x-x_star
    return np.exp(-(abs(length(x, y))**2)/0.01)
    

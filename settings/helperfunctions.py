# module for helper functions
import numpy as np
from settings.settings import INITIAL_SPILL_LOCATION

def calc_triangle_area(coordinates:list):
    a = np.array(coordinates)
    a = np.hstack((a, np.ones((3,1))))

    # calculate the determinant
    determinant = np.linalg.det(a)

    return 0.5 * abs(determinant)

def calc_scaled_normal_vector(coordinates:list):
    """NOT USABLE P.T."""
    outward_vector = []
    for pts_inx in range(3):
        x1, y1 = coordinates[pts_inx]
        x2, y2 = coordinates[(pts_inx+1) % 3]
        dx = x2 - x1
        dy = y2 - y1
        edge_vector = np.array([dx, dy])
        edge_length = np.linalg.norm(edge_vector)
        normal_vector = np.array([dy, -dx])
        normal_length = np.linalg.norm(normal_vector)
        scaled_vector = normal_vector / normal_length * edge_length
        outward_vector.append(scaled_vector)
    return outward_vector

# Pseudo code - need to be implemented with correct attributes
def flux_function(Cell_index1, Cell_index2, nu, v):
    """NOT USABLE P.T."""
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
    

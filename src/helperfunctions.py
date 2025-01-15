# module for helper functions
import numpy as np
# from config.settings import INITIAL_SPILL_LOCATION

def flowfunction(x, y):
    return y - 0.2*x, -x

def calc_triangle_area(coordinates:list) -> float:
    a = np.array(coordinates)
    a = np.hstack((a, np.ones((3,1))))

    # calculate the determinant
    determinant = np.linalg.det(a)

    return 0.5 * abs(determinant)

# function to calculate initial spread of spill
def init_amount(x, y, init_loc:tuple|list):
    x_star = np.array(init_loc)
    x = np.array((x, y))
    x, y = x-x_star
    return np.exp(-(abs(length(x, y))**2)/0.01)

# Pythagorian length of a vector
def length(x, y):
    V = np.array([x, y])
    return np.linalg.norm(V)

def calc_scaled_normal_vector(points_list:list, centerpoint:tuple):
    """
    use two point as input to calculate the scaled_normal_vector
    
    """
    center_x, center_y = centerpoint # unpacking the centerpoint coordinate tuple
    # calculate the norm vector by default in the clockwise direction.
    dx, dy = (points_list[0][0] - points_list[1][0], points_list[0][1] - points_list[1][1])
    edge_vector = np.array([dx, dy])
    edge_length = np.linalg.norm(edge_vector) # calculate the length of edge
    tmp_normal_vector = np.array([dy, -dx])

    # calculate the vector from centre point to each point
    cp_x = points_list[0][0] - center_x
    cp_y = points_list[0][1] - center_y
    cp_vertor = np.array([cp_x, cp_y])

    # make sure the direction of the normal vector is outward
    if np.dot(tmp_normal_vector, cp_vertor) > 0:
        normal_vector = tmp_normal_vector
    else:
        normal_vector = np.array([-dy, dx])

    # calculate the scaled normal vector
    normal_length = np.linalg.norm(normal_vector)
    scaled_vector = normal_vector / normal_length * edge_length
    return scaled_vector

def avg_velocity(v1:tuple[float,float], v2:tuple[float,float]) -> tuple[float,float]:
    x1, y1 = v1
    x2, y2 = v2
    return (x1+x2)/2, (y1 + y2)/2

def flux_function(amount_1, amount_2, v1:tuple[float,float],v2:tuple[float,float],nu:np.ndarray) -> float:
    """
    This must be rewritten. Code has been modified.

    :param amount_1: amount in cell of interest
    :param amount_2: amount in cell 2 (neighbour of interest)
    :param v1: velocity vector at the center point of the cell of interest
    :param v2: velocity vector at the center point of the neighbour cell of interest
    :param nu: corresponding outer normal vector for the neighbour cell of interest
    :return: flux between the two cells
    """
    v = np.array(avg_velocity(v1, v2))
    dot = np.dot(nu, v)
    if dot > 0:
        return amount_1 * dot
    return amount_2 * dot

def deltatime(start, stop, steps):
    return round((stop-start)/steps, 5)

def linspace(start, stop, steps):
    return np.linspace(start, stop, num=steps)

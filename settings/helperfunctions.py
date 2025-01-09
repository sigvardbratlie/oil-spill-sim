# module for helper functions
import numpy as np
from settings.settings import INITIAL_SPILL_LOCATION

def calc_triangle_area(coordinates:list):
    a = np.array(coordinates)
    a = np.hstack((a, np.ones((3,1))))

    # calculate the determinant
    determinant = np.linalg.det(a)

    return 0.5 * abs(determinant)

def calc_scaled_normal_vector(coordinates:list, centerpoint:tuple):
    """The design is incomplete, need to find the best way when considering the flux function"""
    outward_vector = []
    center_x, center_y = centerpoint # unpacking the centerpoint coordinate tuple
    for pts_inx in range(3):
        # calculate the norm vector by default in the clockwise direction.
        x1, y1 = coordinates[pts_inx] # unpacking the points coordinate list 
        x2, y2 = coordinates[(pts_inx+1) % 3] # 
        dx = x2 - x1
        dy = y2 - y1
        edge_vector = np.array([dx, dy])
        edge_length = np.linalg.norm(edge_vector) # calculate the length of edge
        tmp_normal_vector = np.array([dy, -dx])

        # calculate the vector from centre point to each point
        cp_x = x1 - center_x
        cp_y = y1 - center_y
        cp_vertor = np.array([cp_x, cp_y])

        # make sure the direction of the normal vector is outward
        if np.inner(tmp_normal_vector, cp_vertor)>0:
            normal_vector = tmp_normal_vector
        else:
            normal_vector = np.array([-dy, dx])

        # calculate the scaled normal vector
        normal_length = np.linalg.norm(normal_vector)
        scaled_vector = normal_vector / normal_length * edge_length
        outward_vector.append(scaled_vector)
    return outward_vector

# try to simplify the function which only use two point as input. 
def calc_scaled_normal_vector_tmp(p1:list, p1_index:int, p2:list, p2_index:int, centerpoint:tuple):
    """The design is incomplete, need to find the best way when considering the flux function"""
    outward_vector = {}
    center_x, center_y = centerpoint # unpacking the centerpoint coordinate tuple
    # calculate the norm vector by default in the clockwise direction.
    dx, dy = (p1[0] - p2[0], p1[1] - p2[1])
    edge_vector = np.array([dx, dy])
    edge_length = np.linalg.norm(edge_vector) # calculate the length of edge
    tmp_normal_vector = np.array([dy, -dx])

    # calculate the vector from centre point to each point
    cp_x = x1 - p1[0]
    cp_y = y1 - p1[1]
    cp_vertor = np.array([cp_x, cp_y])

    # make sure the direction of the normal vector is outward
    if np.dot(tmp_normal_vector, cp_vertor) > 0:
        normal_vector = tmp_normal_vector
    else:
        normal_vector = np.array([-dy, dx])

    # calculate the scaled normal vector
    normal_length = np.linalg.norm(normal_vector)
    scaled_vector = normal_vector / normal_length * edge_length
    outward_vector[tuple([p1_index, p2_index])] = scaled_vector # we can compare this index with the shared point which can be obtained in the store_neighbour function
    return outward_vector

# Pseudo code - need to be implemented with correct attributes
def flux_function(amount_1, amount_2, v1:tuple[float,float],v2:tuple[float,float],nu:tuple[float,float]) -> tuple[float,float]:
    """
    :param amount_1: amount in cell of interest
    :param amount_2: amount in cell 2 (neighbour of interest)
    :param v1: velocity vector at the center point of the cell of interest
    :param v2: velocity vector at the center point of the neighbour cell of interest
    :param nu: corresponding outer normal vector for the neighbour cell of interest
    :return: flux between the two cells
    """
    v = avg_velocity(v1, v2)
    dot = np.dot(nu, v)
    if dot > 0:
        return amount_1 * dot
    return amount_2 * dot

def avg_velocity(v1:tuple[float,float], v2:tuple[float,float]) -> tuple[float,float]:
    x =( v1[0] + v2[0]) / 2
    y = (v1[1] + v2[1]) / 2
    return (x, y)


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
    

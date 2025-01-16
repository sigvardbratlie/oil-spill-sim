"""
This module provides the basic formula functions 
and arithmetic operations required in the simulation process.
"""

import numpy as np

def flowfunction(x:float, y:float)-> tuple:
    """
    Calculate the flow field for oil movement at a specific point.

    Parameters:
        x(float): x-coordinate value
        y(float): y-coordinate value

    Returns:
        tuple: The flow filed (velocity vector) at the input point
    """
    return y - 0.2*x, -x

def calc_triangle_area(coordinates:list) -> float:
    """
    Calculate the area of the triangle cell given its vertex coordinates.

    Parameters:
        coordinates(list[tuple[float, float]]): 
        A list of three tuples, where each tuple contains the (x, y) coordinates of a vertex of the triangle.

    Returns:
        float: The area of the triangle. 
    """
    a = np.array(coordinates)
    a = np.hstack((a, np.ones((3,1))))

    # calculate the determinant
    determinant = np.linalg.det(a)

    return 0.5 * abs(determinant)

def init_amount(x:float, y:float, init_loc:tuple|list) -> float:
    """
    Calculate the initial amount of oil at a given position based on an oil spill location.

    Parameters:
        x(float): x-coordinate value
        y(float): y-coordinate value
        init_loc(tuple|list): A tuple or list containing the (x, y) coordinates of the oil spill location

    Returns:
        float: The initial oil amount of the input point.
    """
    x_star = np.array(init_loc)
    x = np.array((x, y))
    x, y = x-x_star
    return np.exp(-(abs(length(x, y))**2)/0.01)

def length(x:float, y:float) -> float:
    """
    Calculate the length or magnitude of a 2D vector.

    Parameters:
        x(float): x-coordinate value
        y(float): y-coordinate value

    Returns:
        float: The length of the input vector.
    """
    V = np.array([x, y])
    return np.linalg.norm(V)

def calc_scaled_normal_vector(points_list:list[tuple[float, float]], centerpoint:tuple[float,float])-> np.ndarray:
    """
    Calculate the scaled normal vector of one edge of an triangle cell, ensuring it points outward.

    Parameters:
        points_list(list[tuple[float, float]]): 
            A list containing two tuples, where each tuple represents the (x, y) coordinates of the points defining the edge.
        centerpoint(tuple[float,float]): 
            A tuple containing the (x, y) coordinates of the triangle cell's center.

    Returns:
        np.array: The scaled normal vector pointing outward.

    Notes:
        The scaled normal vector is adjusted to point outward by verifying the dot product 
        between the vector and the direction vector from the centerpoint to a vertex of the triangle.
        If the vector points inward, its direction is inverted to ensure it points outward.
    """
    center_x, center_y = centerpoint # unpacking the centerpoint coordinate tuple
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
    """
    Calculate the avarage of velocity vector between one cell of interest and one corrsponding neighbor cell.

    Parameters:
        v1(tuple): The tuple representing the coordinates of velocity vector at the center point of cell1.
        v2(tuple): The tuple representing the coordinates of velocity vector at the center point of cell2.

    Returns: 
        tuple[float,float]: A tuple representing the average velocity vector between two cells. 
    """
    x1, y1 = v1
    x2, y2 = v2
    return (x1+x2)/2, (y1 + y2)/2

def flux_function(amount_1:float|int, amount_2:float|int, v1:tuple[float,float],v2:tuple[float,float],nu:np.ndarray) -> float:
    """
    Calculate the flux between one cell of interest and one corrsponding neighbor cell.

    Parameters:
        amount_1(float|int): The oil amount in cell1 (cell of interest).
        amount_2(float|int): The oil amount in cell2 (neighbour of interest).
        v1(tuple[float,float]): The velocity vector at the center point of cell1 (cell of interest).
        v2(tuple[float,float]): The velocity vector at the center point of cell2 (neighbour of interest).
        nu(np.ndarray): The outer scaled normal vector of cell1, calculated by the shard edge between cell1 and cell2.

    Returns: 
        float: The flux value between cell1 (cell of interest) and cell2 (neighbour of interest).
    """
    v = np.array(avg_velocity(v1, v2))
    dot = np.dot(nu, v)
    if dot > 0:
        return amount_1 * dot
    return amount_2 * dot

def deltatime(start:float|int, stop:float|int, steps:int) -> float:
    """
    Calculate the time step (delta time) for a simulation.

    Parameters:
        start(float|int): The starting time of the simulation.
        stop(float|int): The end time of the simulation.
        steps(int): The total number of simulation steps.

    Returns: 
        float: The time step (delta time) for each simulation step, rounded to five decimal places.
    """
    return round((stop-start)/steps, 5)

def linspace(start:float|int, stop:float|int, steps:int)-> np.ndarray:
    """
    Generate a sequence of given a specific range

    Parameters:
        start(float|int): The starting value of the sequence.
        stop(float|int): The end value of the sequence.
        steps(int): The total number of values in the sequence.
        
    Returns: 
        An array of evenly spaced values between start and stop.

    Notes:
        The result will include both the starting and stop values.
    """
    return np.linspace(start, stop, num=steps)

"""
This module provides the basic formula functions 
and arithmetic operations required in the simulation process.
"""
import numpy as np
# from config.settings import INITIAL_SPILL_LOCATION

def flowfunction(x:float, y:float)-> tuple:
    """
    Calculate the flow field for oil movement at a specific point.

    Parameters:
        x(float): x-coordinate value
        y(float): y-coordinate value

    Returns:
        tuple: The flow filed (velocity vector) at the input point
    """
    return y - 0.2*x, -x

def calc_triangle_area(coordinates:list) -> float:
    """
    Calculate the area of the triangle cell given its vertex coordinates.

    Parameters:
        coordinates(list[tuple[float, float]]): 
        A list of three tuples, where each tuple contains the (x, y) coordinates of a vertex of the triangle.

    Returns:
        float: The area of the triangle. 
    """
    a = np.array(coordinates)
    a = np.hstack((a, np.ones((3,1))))

    # calculate the determinant
    determinant = np.linalg.det(a)

    return 0.5 * abs(determinant)

def init_amount(x:float, y:float, init_loc:tuple|list) -> float:
    """
    Calculate the initial amount of oil at a given position based on an oil spill location.

    Parameters:
        x(float): x-coordinate value
        y(float): y-coordinate value
        init_loc(tuple|list): A tuple or list containing the (x, y) coordinates of the oil spill location

    Returns:
        float: The initial oil amount of the input point.
    """
    x_star = np.array(init_loc)
    x = np.array((x, y))
    x, y = x-x_star
    return np.exp(-(abs(length(x, y))**2)/0.01)

def length(x:float, y:float) -> float:
    """
    Calculate the length or magnitude of a 2D vector.

    Parameters:
        x(float): x-coordinate value
        y(float): y-coordinate value

    Returns:
        float: The length of the input vector.
    """
    V = np.array([x, y])
    return np.linalg.norm(V)

def calc_scaled_normal_vector(points_list:list[tuple[float, float]], centerpoint:tuple[float,float])-> np.ndarray:
    """
    Calculate the scaled normal vector of one edge of an triangle cell, ensuring it points outward.

    Parameters:
        points_list(list[tuple[float, float]]): 
            A list containing two tuples, where each tuple represents the (x, y) coordinates of the points defining the edge.
        centerpoint(tuple[float,float]): 
            A tuple containing the (x, y) coordinates of the triangle cell's center.

    Returns:
        np.array: The scaled normal vector pointing outward.

    Notes:
        The scaled normal vector is adjusted to point outward by verifying the dot product 
        between the vector and the direction vector from the centerpoint to a vertex of the triangle.
        If the vector points inward, its direction is inverted to ensure it points outward.
    """
    center_x, center_y = centerpoint # unpacking the centerpoint coordinate tuple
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
    """
    Calculate the avarage of velocity vector between one cell of interest and one corrsponding neighbor cell.

    Parameters:
        v1(tuple): The tuple representing the coordinates of velocity vector at the center point of cell1.
        v2(tuple): The tuple representing the coordinates of velocity vector at the center point of cell2.

    Returns: 
        tuple[float,float]: A tuple representing the average velocity vector between two cells. 
    """
    x1, y1 = v1
    x2, y2 = v2
    return (x1+x2)/2, (y1 + y2)/2

def flux_function(amount_1:float|int, amount_2:float|int, v1:tuple[float,float],v2:tuple[float,float],nu:np.ndarray) -> float:
    """
    Calculate the flux between one cell of interest and one corrsponding neighbor cell.

    Parameters:
        amount_1(float|int): The oil amount in cell1 (cell of interest).
        amount_2(float|int): The oil amount in cell2 (neighbour of interest).
        v1(tuple[float,float]): The velocity vector at the center point of cell1 (cell of interest).
        v2(tuple[float,float]): The velocity vector at the center point of cell2 (neighbour of interest).
        nu(np.ndarray): The outer scaled normal vector of cell1, calculated by the shard edge between cell1 and cell2.

    Returns: 
        float: The flux value between cell1 (cell of interest) and cell2 (neighbour of interest).
    """
    v = np.array(avg_velocity(v1, v2))
    dot = np.dot(nu, v)
    if dot > 0:
        return amount_1 * dot
    return amount_2 * dot

def deltatime(start:float|int, stop:float|int, steps:int) -> float:
    """
    Calculate the time step (delta time) for a simulation.

    Parameters:
        start(float|int): The starting time of the simulation.
        stop(float|int): The end time of the simulation.
        steps(int): The total number of simulation steps.

    Returns: 
        float: The time step (delta time) for each simulation step, rounded to five decimal places.
    """
    return round((stop-start)/steps, 5)

def linspace(start:float|int, stop:float|int, steps:int)-> np.ndarray:
    """
    Generate a sequence of given a specific range

    Parameters:
        start(float|int): The starting value of the sequence.
        stop(float|int): The end value of the sequence.
        steps(int): The total number of values in the sequence.
        
    Returns: 
        An array of evenly spaced values between start and stop.

    Notes:
        The result will include both the starting and stop values.
    """
    return np.linspace(start, stop, num=steps)
"""
This module provides the basic formula functions 
and arithmetic operations required in the simulation process.
"""
import numpy as np
# from config.settings import INITIAL_SPILL_LOCATION

def flowfunction(x:float, y:float)-> tuple:
    """
    Calculate the flow field for oil movement at a specific point.

    Parameters:
        x(float): x-coordinate value
        y(float): y-coordinate value

    Returns:
        tuple: The flow filed (velocity vector) at the input point
    """
    return y - 0.2*x, -x

def calc_triangle_area(coordinates:list) -> float:
    """
    Calculate the area of the triangle cell given its vertex coordinates.

    Parameters:
        coordinates(list[tuple[float, float]]): 
        A list of three tuples, where each tuple contains the (x, y) coordinates of a vertex of the triangle.

    Returns:
        float: The area of the triangle. 
    """
    a = np.array(coordinates)
    a = np.hstack((a, np.ones((3,1))))

    # calculate the determinant
    determinant = np.linalg.det(a)

    return 0.5 * abs(determinant)

def init_amount(x:float, y:float, init_loc:tuple|list) -> float:
    """
    Calculate the initial amount of oil at a given position based on an oil spill location.

    Parameters:
        x(float): x-coordinate value
        y(float): y-coordinate value
        init_loc(tuple|list): A tuple or list containing the (x, y) coordinates of the oil spill location

    Returns:
        float: The initial oil amount of the input point.
    """
    x_star = np.array(init_loc)
    x = np.array((x, y))
    x, y = x-x_star
    return np.exp(-(abs(length(x, y))**2)/0.01)

def length(x:float, y:float) -> float:
    """
    Calculate the length or magnitude of a 2D vector.

    Parameters:
        x(float): x-coordinate value
        y(float): y-coordinate value

    Returns:
        float: The length of the input vector.
    """
    V = np.array([x, y])
    return np.linalg.norm(V)

def calc_scaled_normal_vector(points_list:list[tuple[float, float]], centerpoint:tuple[float,float])-> np.ndarray:
    """
    Calculate the scaled normal vector of one edge of an triangle cell, ensuring it points outward.

    Parameters:
        points_list(list[tuple[float, float]]): 
            A list containing two tuples, where each tuple represents the (x, y) coordinates of the points defining the edge.
        centerpoint(tuple[float,float]): 
            A tuple containing the (x, y) coordinates of the triangle cell's center.

    Returns:
        np.array: The scaled normal vector pointing outward.

    Notes:
        The scaled normal vector is adjusted to point outward by verifying the dot product 
        between the vector and the direction vector from the centerpoint to a vertex of the triangle.
        If the vector points inward, its direction is inverted to ensure it points outward.
    """
    center_x, center_y = centerpoint # unpacking the centerpoint coordinate tuple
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
    """
    Calculate the avarage of velocity vector between one cell of interest and one corrsponding neighbor cell.

    Parameters:
        v1(tuple): The tuple representing the coordinates of velocity vector at the center point of cell1.
        v2(tuple): The tuple representing the coordinates of velocity vector at the center point of cell2.

    Returns: 
        tuple[float,float]: A tuple representing the average velocity vector between two cells. 
    """
    x1, y1 = v1
    x2, y2 = v2
    return (x1+x2)/2, (y1 + y2)/2

def flux_function(amount_1:float|int, amount_2:float|int, v1:tuple[float,float],v2:tuple[float,float],nu:np.ndarray) -> float:
    """
    Calculate the flux between one cell of interest and one corrsponding neighbor cell.

    Parameters:
        amount_1(float|int): The oil amount in cell1 (cell of interest).
        amount_2(float|int): The oil amount in cell2 (neighbour of interest).
        v1(tuple[float,float]): The velocity vector at the center point of cell1 (cell of interest).
        v2(tuple[float,float]): The velocity vector at the center point of cell2 (neighbour of interest).
        nu(np.ndarray): The outer scaled normal vector of cell1, calculated by the shard edge between cell1 and cell2.

    Returns: 
        float: The flux value between cell1 (cell of interest) and cell2 (neighbour of interest).
    """
    v = np.array(avg_velocity(v1, v2))
    dot = np.dot(nu, v)
    if dot > 0:
        return amount_1 * dot
    return amount_2 * dot

def deltatime(start:float|int, stop:float|int, steps:int) -> float:
    """
    Calculate the time step (delta time) for a simulation.

    Parameters:
        start(float|int): The starting time of the simulation.
        stop(float|int): The end time of the simulation.
        steps(int): The total number of simulation steps.

    Returns: 
        float: The time step (delta time) for each simulation step, rounded to five decimal places.
    """
    return round((stop-start)/steps, 5)

def linspace(start:float|int, stop:float|int, steps:int)-> np.ndarray:
    """
    Generate a sequence of given a specific range

    Parameters:
        start(float|int): The starting value of the sequence.
        stop(float|int): The end value of the sequence.
        steps(int): The total number of values in the sequence.
        
    Returns: 
        An array of evenly spaced values between start and stop.

    Notes:
        The result will include both the starting and stop values.
    """
    return np.linspace(start, stop, num=steps)

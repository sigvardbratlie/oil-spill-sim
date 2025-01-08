# module to handle geometry calculations
import numpy as np

def calc_triangle_area(coordinates:list):
    a = np.array(coordinates)
    print(a)
    a = np.hstack((a, np.ones((3,1))))

    # calculate the determinant
    determinant = np.linalg.det(a)

    return 0.5 * abs(determinant)



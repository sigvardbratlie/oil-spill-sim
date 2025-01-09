import sys
sys.path.append("..")
from settings.helperfunctions import *
import pytest
import numpy as np

@pytest.fixture(scope='module')
def test_state_coor() -> tuple[float,float]:
    x = np.random.random()
    y = np.random.random()
    return x,y

@pytest.fixture(scope='module')
def test_state_corrlist(test_state_coor):
    coor_list = []
    for _ in range(3):
        coor_list.append(test_state_coor)
    return coor_list


def test_triangle_area(test_state_corrlist):
    res = calc_triangle_area(test_state_corrlist)
    assert res != None, 'area is not None'
    assert isinstance(res,float), 'area is not float' 




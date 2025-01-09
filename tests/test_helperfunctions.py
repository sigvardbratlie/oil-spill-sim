import sys
sys.path.append("..")
from settings.helperfunctions import *
import pytest
import numpy as np

@pytest.fixture(scope='module')
def test_state_vector() -> tuple[float,float]:
    x = np.random.random()
    y = np.random.random()
    return x,y

@pytest.fixture(scope='module')
def test_state_vectorlist(test_state_vector):
    coor_list = []
    for _ in range(3):
        coor_list.append(test_state_vector)
    return coor_list


def test_triangle_area(test_state_vectorlist):
    res = calc_triangle_area(test_state_vectorlist)
    assert res != None, 'area is not None'
    assert isinstance(res,float), 'area is not float' 

def test_spill():
    res = spill(0.33,0.20)
    assert res != None, 'Output is None'
    assert isinstance(res,float), 'spill value is not float'

def test_length(test_state_vector):
    res = length(*test_state_vector)
    assert res != None, 'Output is None'
    assert isinstance(res,float), 'Length is not float'

def test_normal_vectors():
    pass

def test_avg_velocity(test_state_vector):
    v1 = test_state_vector
    v2 = test_state_vector
    res = avg_velocity(v1,v2)
    assert res != None, 'Output is None'
    assert isinstance(res,tuple), 'Output is not a tuple'

def test_flux(test_state_vector):
    v1 = test_state_vector
    v2 = test_state_vector
    nu = np.array((test_state_vector))
    amount_1 = 0.3
    amount_2 = 0.2
    res = flux_function(amount_1,amount_2,v1,v2,nu)
    assert res != None, 'Output is None'
    assert isinstance(res,float), 'Output is not float'

    









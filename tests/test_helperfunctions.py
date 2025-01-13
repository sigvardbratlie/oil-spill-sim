import sys
sys.path.append("..")
from src.helperfunctions import *
import pytest
import tomllib
from pathlib import Path
import numpy as np

@pytest.fixture(scope='module')
def test_state_vector() -> tuple[float,float]:
    x = np.random.random()
    y = np.random.random()
    return x,y

@pytest.fixture(scope='module')
def test_state_cfg():
    path = Path(".") / 'config/input.toml'
    print(path.resolve())
    with path.open(mode='rb') as fp:
        cfg = tomllib.load(fp)
    return cfg

@pytest.fixture(scope='module')
def test_state_points(test_state_vector):
    shared_point = []
    for _ in range(2):
        shared_point.append(test_state_vector)
    return shared_point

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

def test_initial_amount(test_state_cfg):
    res = init_amount(0.33,0.20,test_state_cfg['geometry']['start_point'])
    assert res != None, 'Output is None'
    assert isinstance(res,float), 'spill value is not float'

def test_length(test_state_vector):
    res = length(*test_state_vector)
    assert res != None, 'Output is None'
    assert isinstance(res,float), 'Length is not float'

@pytest.mark.parametrize("points_list, centerpoint, result_normal_vector", 
    [([(1, 1), (4, 1)], (7 / 3, -1 / 3), np.array([0, 3])),
     ([(2, 2), (6, 2)], (4, 0), np.array([0, 4]))
    ])

def test_normal_vectors(points_list,centerpoint,result_normal_vector):
    cal_normal_vector = calc_scaled_normal_vector(points_list, centerpoint)
    assert np.array_equal(result_normal_vector, cal_normal_vector), "Output is wrong"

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

    









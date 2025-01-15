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

@pytest.mark.parametrize('p1,p2,p3,exp',[
                        (0.63,0.47),(0.64,0.45),(0.65,0.47),(0.00019999999999999966),
                        (0.26,0.53),(0.27,0.51),(0.28,0.53),(0.0002000000000000001),
                        (0.76,0.15),(0.77,0.13),(0.78,0.15),(0.00019999999999999966),
                         ])
def test_triangle_area(p1,p2,p3,exp):
    res = calc_triangle_area([p1,p2,p3])
    assert np.isclose(res,exp)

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

@pytest.mark.parametrize('v1,v2,exp',[
                         (0.2,0.5),(0.3,0.1),(0.25,0.3),
                         (0.9,0.3),(0.0,0.7),(0.45,0.5),
                         (0,0),(0,0),(0,0)
                         ])
def test_avg_velocity(v1,v2,exp):
    res = avg_velocity(v1,v2)
    assert res == exp, 'Output is None'

def test_flux(test_state_vector):
    v1 = test_state_vector
    v2 = test_state_vector
    nu = np.array((test_state_vector))
    amount_1 = 0.3
    amount_2 = 0.2
    res = flux_function(amount_1,amount_2,v1,v2,nu)
    assert res != None, 'Output is None'
    assert isinstance(res,float), 'Output is not float'

    









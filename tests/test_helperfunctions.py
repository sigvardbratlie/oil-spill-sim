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
                        ((0.63,0.47),(0.64,0.45),(0.65,0.47),0.00019999999999999966),
                        ((0.26,0.53),(0.27,0.51),(0.28,0.53),0.0002000000000000001),
                        ((0.76,0.15),(0.77,0.13),(0.78,0.15),0.00019999999999999966),
                         ])
def test_triangle_area(p1,p2,p3,exp):
    res = calc_triangle_area([p1,p2,p3])
    assert np.isclose(res,exp)

@pytest.mark.parametrize('x,y,init_loc,exp',[
    (0.35,0.45,(0.35,0.45),1),
    (0,0,(0.35,0.45),7.68120468520204e-15),
    (0.6,0.5,(0.8,0.6),0.006737946999085449)
])
def test_initial_amount(x,y,init_loc,exp):
    res = init_amount(x,y,init_loc)
    assert np.isclose(res,exp)

@pytest.mark.parametrize('x,y,exp',[
    (0.35,0.45,0.5700877125),
    (0,0,0),
    (0.9,0.2,0.9219544457)
])
def test_length(x,y,exp):
    res = length(x,y)
    assert np.isclose(res,exp)

@pytest.mark.parametrize("points_list, centerpoint, result_normal_vector", 
    [([(1, 1), (4, 1)], (7 / 3, -1 / 3), np.array([0, 3])),
     ([(2, 2), (6, 2)], (4, 0), np.array([0, 4]))
    ])
def test_normal_vectors(points_list,centerpoint,result_normal_vector):
    cal_normal_vector = calc_scaled_normal_vector(points_list, centerpoint)
    assert np.array_equal(result_normal_vector, cal_normal_vector), "Output is wrong"

@pytest.mark.parametrize('v1,v2,exp',[
                         ((0.2,0.5),(0.3,0.1),(0.25,0.3)),
                         ((0.9,0.3),(0.0,0.7),(0.45,0.5)),
                         ((0,0),(0,0),(0,0))
                         ])
def test_avg_velocity(v1,v2,exp):
    res = avg_velocity(v1,v2)
    assert res == exp, 'Output is None'

@pytest.mark.parametrize('a1,a2,v1,v2,nu,exp', [
                        (0.3,0.4,(0.2,0.5),(0.3,0.1),(0.7,0.3),0.0795),
                        (0.8,0.6,(0.9,0.3),(0.0,0.7),(0.1,0.0),0.036),
                        (-1,0,(0,0),(0,0),(0,0),0)])
def test_flux(a1,a2,v1,v2,nu,exp):
    res = flux_function(a1,a2,v1,v2,nu)
    assert np.isclose(res,exp)

@pytest.mark.parametrize('start,stop,steps,exp',[
    (0.0,1.2,100,0.012),
    (0.5,0.9,10,0.04),
    (1,0.2,10,-0.08)
])
def test_deltatime(start,stop,steps,exp):
    res = deltatime(start,stop,steps)
    assert np.isclose(res,exp)


    









import sys
import pytest
import numpy as np
from src.meshObjects import TriangleCell,Point
import tomllib
import os
from pathlib import Path
from src.mesh import Meshgrid

@pytest.fixture(scope='module')
def test_state_xy():
    X = [np.float64(0.3569133451851231),
    np.float64(0.3759861474357279),
    np.float64(0.3622430440970442)]
    Y = [np.float64(0.4485395032346954),
    np.float64(0.45370435354317),
    np.float64(0.4681511010504064)]
    return X,Y

@pytest.fixture(scope='module')
def test_state_cfg():
    path = Path(".") / 'config/input.toml'
    print(path.resolve())
    with path.open(mode='rb') as fp:
        cfg = tomllib.load(fp)
    return cfg

@pytest.fixture(scope='module')
def test_state():
    path = Path(".") / 'config/input.toml'
    with path.open(mode='rb') as fp:
        cfg = tomllib.load(fp)
    msh = Meshgrid(cfg)
    return msh._cells[452]



def test_point_constructor(test_state_xy):
    p = Point(0,test_state_xy[0],test_state_xy[0])
    assert p.x != None, 'x coordinate is None'
    assert p.y != None, 'y coordinate is None'
    assert p.index != None, 'index is None'
def test_area(test_state,test_state_xy):
    x,y = test_state_xy[0],test_state_xy[1]
    a = (x[0]*(y[1]-y[2])+x[1]*(y[2]-y[0])+x[2]*(y[0]-y[1]))/2
    res = test_state.calculate_area()
    assert res > 0, 'output less than zero'
    assert isinstance(res,float), 'output is not float'
    assert np.isclose(res,a), 'wrong output'
def test_amount(test_state,test_state_cfg):
    start_point = test_state_cfg['geometry']['start_point']
    start_point = np.array(start_point)
    test_state.calculate_initial_amount(start_point)
    assert test_state.amount > 0, 'output less than zero'
    assert isinstance(test_state.amount,float), 'output is not float'
def test_centerpoint(test_state,test_state_xy):
    x,y = test_state_xy
    xc = 0
    yc = 0
    for X,Y in zip(x,y):
        xc += X / 3
        yc += Y / 3
    res = test_state.calculate_centerpoint()
    assert res != None, 'output is None'
    assert isinstance(res,tuple),'output is not tuple'
    assert np.allclose(res,(xc,yc)), 'wrong output'
def test_velocity(test_state):
    res = test_state.calculate_velocity()
    assert res != None, 'output is None'
    assert isinstance(res,tuple),'output is not tuple'
def test_get_coordinates(test_state):
    res = test_state.get_coordinates()
    assert isinstance(res,list), 'output not a list'
    assert len(res[0])==2,'output has not 2 points'
def test_update_amount(test_state):
    amount_before = test_state.amount
    print(amount_before)
    test_state.update_amount(0.01)
    print(test_state.amount)
    assert amount_before!=test_state.amount,'Amount has not decreased'
    assert test_state.amount>=0,'amount is less then zero'
def test_triangle_constructor(test_state):
    assert test_state.index != None, 'index is None'
    assert len(test_state.points) == 3, 'point list is not len(3)'
    assert test_state.centerpoint != None, 'center point not calculated'
    assert isinstance(test_state.centerpoint,tuple)
    # assert test_state.amount > 0, 'oil amount not correctly initiated'
    assert isinstance(test_state.velocity,tuple), 'velocity not a tuple'
    assert test_state.velocity != None,'velocity is None'
    assert test_state.area >0,'Area not correctly initiated'








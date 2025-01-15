import sys
import pytest
import numpy as np
from src.meshObjects import TriangleCell,Point
import tomllib
import os
from pathlib import Path
from src.mesh import Meshgrid
from src.logger import Logger

@pytest.fixture(scope='module')
def test_state():
    path = Path(".") / 'config/input.toml'
    with path.open(mode='rb') as fp:
        cfg = tomllib.load(fp)
    msh = Meshgrid(cfg,Logger("test"))
    return msh._cells[452]

    
def test_area_zero(test_state):
    '''tests if the area is greater than zero '''
    res = test_state.calculate_area()
    assert res > 0, 'output less than zero'

def test_area_zero(test_state):
    '''controll of the calculated value of the area'''
    x = [p.x for p in test_state.points]
    y = [p.y for p in test_state.points]
    a = (x[0]*(y[1]-y[2])+x[1]*(y[2]-y[0])+x[2]*(y[0]-y[1]))/2
    res = test_state.calculate_area()
    assert np.isclose(res,a), 'wrong output'

def test_init_amount_zero(test_state):
    start_point = np.array((0.35,0.45))
    test_state.calculate_initial_amount(start_point)
    assert test_state.amount > 0, 'output less than zero'
    assert isinstance(test_state.amount,float), 'output is not float'

def test_init_amount_one(test_state):
    'test to assure the amount is the maximum amount in a cell'
    start_point = np.array((0.35,0.45))
    test_state.calculate_initial_amount(start_point)
    assert test_state.amount < 1, 'output greater than one'

def test_centerpoint_value(test_state):
    '''controll of the calculated value of the centerpoint.'''
    x = [p.x for p in test_state.points]
    y = [p.y for p in test_state.points]
    xc = 0
    yc = 0
    for X,Y in zip(x,y):
        xc += X / 3
        yc += Y / 3
    res = test_state.calculate_centerpoint()
    assert np.allclose(res,(xc,yc)), 'centerpoint calculation is not correct'

def test_velocity(test_state):
    '''test to controll the velocity function'''
    x = test_state.centerpoint[0]
    y = test_state.centerpoint[1]
    a = np.array([y-0.2*x,-x])
    res = test_state.calculate_velocity()
    assert np.allclose(res,a), 'Velocity calculation is not correct'


def test_get_coordinates_n_points(test_state):
    '''test to controll the format of the get_coordinates function'''
    res = test_state.get_coordinates()
    assert len(res[0])==2,'output has not 2 points'

def test_get_coordinates_n(test_state):
    '''test to controll that the get_coordinates function gives three points'''
    res = test_state.get_coordinates()
    assert len(res)==3,'output has not 2 points'

def test_get_coordinates_values(test_state):
    '''test to controll the values of the coordinates'''
    x = test_state.points[0].x
    y = test_state.points[0].y
    a = (x,y)
    res = test_state.get_coordinates()
    assert np.allclose(res[0],a),'the coordinates does not match'

def test_update_amount_change(test_state):
    test_state.amount = 0.9
    test_state.update_amount(0.01)
    assert test_state!=test_state.amount,'Amount has not changed'
    assert test_state.amount>=0,'amount is less then zero'

def test_update_amount_zero(test_state):
    test_state.amount = -1
    test_state.update_amount(0.01)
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








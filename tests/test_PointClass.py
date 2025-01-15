from src.meshObjects import Point
import pytest


@pytest.fixture(scope='module')
def test_state():
    x = 0.35
    y = 0.45
    idx = 10
    return Point(idx,x,y)

def test_constructor_x(test_state):
    '''test if the x attribute is being initiated correctly'''
    assert test_state.x == 0.35, 'x value is not correct'

def test_constructor_y(test_state):
    '''test if the x attribute is being initiated correctly'''
    assert test_state.y == 0.45, 'x value is not correct'

def test_constructor_idx(test_state):
    '''test if the x attribute is being initiated correctly'''
    assert test_state.index == 10, 'x value is not correct'




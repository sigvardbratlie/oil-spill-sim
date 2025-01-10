import sys
sys.path.append("..")
import pytest
import numpy as np
from src.meshObjects import TriangleCell,Point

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
def test_state(test_state_xy):
    x,y = test_state_xy
    points = []
    for i,(X,Y) in enumerate(zip(x,y)):
        points.append(Point(i,X,Y))
    return TriangleCell(0,points)

def test_area():
    pass
def test_amount():
    pass
def test_centerpoint():
    pass
def test_velocity():
    pass

def test_constructor(test_state,test_state_xy):
    x,y = test_state_xy
    xc = 0
    yc = 0
    for X,Y in zip(x,y):
        xc += X / 3
        yc += Y / 3
    print(xc,yc)
    print(test_state.centerpoint)

    assert test_state.index != None, 'index is None'
    assert len(test_state.points) == 3, 'point list is not len(3)'
    assert test_state.centerpoint != None, 'center point not calculated'
    assert np.allclose(test_state.centerpoint,(xc,yc))
    assert isinstance(test_state.centerpoint,tuple)
    assert test_state.amount > 0, 'oil amount not correctly initiated'
    assert isinstance(test_state.velocity,tuple), 'velocity not a tuple'
    assert test_state.velocity != None,'velocity is None'
    assert test_state.area >0,'Area not correctly initiated'








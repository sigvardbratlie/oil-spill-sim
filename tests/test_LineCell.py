import sys
sys.path.append("..")
import pytest
from src.mesh import Meshgrid
from src.meshObjects import LineCell,Point
import toml
import numpy as np

@pytest.fixture(scope='module')
def test_state():
    config = toml.load('./config/input.toml')
    mesh = Meshgrid(config)
    return mesh

@pytest.fixture(scope='module')
def test_state_xy():
    X = [np.float64(0.01999999999996237), np.float64(0.03999999999992186)]
    Y = [np.float64(0.0), np.float64(0.0)]
    return X,Y

@pytest.fixture(scope='module')
def test_state_linecells(test_state_xy):
    x,y = test_state_xy
    points = []
    for i,(X,Y) in enumerate(zip(x,y)):
        points.append(Point(i,X,Y))
        print(points)
    return LineCell(1,points)


def test_linecell_attribute_static(test_state):
    """
    Test if the linecell has the correct static attributes(type,amount,area,velocity) and their values
    """
    expected_attributes = {
    "type": "LineCell",
    "amount": 0,
    "area": None,
    "velocity": tuple((0,0))}
    for cell_index in range(178): # 178 is the number of linecells
        cell_1 = test_state(cell_index)
        for attr, value in expected_attributes.items():
            assert hasattr(cell_1, attr), f"The linecell doesn't have {attr} attribute"
            assert getattr(cell_1, attr) == value, f"The linecell {attr} attribute has wrong value"

def test_linecell_attribute_dynamic(test_state):
    """
    Test if the specific linecell has the correct dynamic attributes(points,neighbors,centerpoint) and their values
    """
    cell_1 = test_state(1)
    assert hasattr(cell_1, "points"), f"The linecell doesn't have points attribute"
    assert isinstance(cell_1.points,list), f"The points attribute is a list"
    assert len(cell_1.points) == 2, f"The points attribute is not of length 2"
    assert hasattr(cell_1, "neighbors"), f"The linecell doesn't have neighbors attribute"
    assert isinstance(cell_1.neighbors,list), f"The neighbors attribute is a list"
    assert hasattr(cell_1, "centerpoint"), f"The linecell doesn't have centerpoint attribute"
    assert getattr(cell_1, "centerpoint") == (np.float64(0.029999999999942115), np.float64(0.0)), f"The centerpoint attribute is wrong"



def test_linecell_method_centerpoint(test_state_linecells,test_state_xy):
    cell_1 = test_state_linecells
    print(cell_1)
    x, y = test_state_xy
    xc = 0
    yc = 0
    for X,Y in zip(x,y):
        xc += X / 2
        yc += Y / 2
    res = cell_1.calculate_centerpoint()
    print(res)
    assert res != None, 'output is None'
    assert isinstance(res,tuple),'output is not tuple'
    assert np.allclose(res,(xc,yc)), 'wrong output'

def test_linecell_method_centerpoint(test_state_linecells,test_state_xy):
    cell_1 = test_state_linecells
    print(cell_1)
    x, y = test_state_xy
    xc = 0
    yc = 0
    for X,Y in zip(x,y):
        xc += X / 2
        yc += Y / 2
    res = cell_1.calculate_centerpoint()
    print(res)
    assert res != None, 'output is None'
    assert isinstance(res,tuple),'output is not tuple'
    assert np.allclose(res,(xc,yc)), 'wrong output'



import sys
sys.path.append("..")
import pytest
from src.mesh import Meshgrid
from src.meshObjects import TriangleCell, LineCell,Point
import tomllib
import numpy as np
from pathlib import Path

@pytest.fixture(scope='module')
def test_state():
    path = Path(".") / 'config/input.toml'
    with path.open(mode='rb') as fp:
        config = tomllib.load(fp)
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

# Q: do we need to store the linecell neighbors of the linecell object?
def test_linecell_method_store_neighbour(test_state):
    cell_1 = test_state(1)
    potential_ngh_1 = LineCell(0,[Point(0, np.float64(-0.0), np.float64(-0.0)),Point(8, np.float64(0.01999999999996237), np.float64(0.0))])
    potential_ngh_2 = TriangleCell(3229,[Point(8, np.float64(0.01999999999996237), np.float64(0.0)),Point(9, np.float64(0.03999999999992186), np.float64(0.0)), Point(1752, np.float64(0.03013372332700005), np.float64(0.01188081365559615))])
    ngh_index_list = [ngh.index for ngh in cell_1.neighbors]
    cell_1.store_neighbour(potential_ngh_1)
    cell_1.store_neighbour(potential_ngh_2)
    assert len(cell_1.neighbors) >= 1, "cell_1 has wrong number of neighbors"
    assert potential_ngh_1.index in ngh_index_list, "potential_ngh_1 is not in cell_1 neighbors"
    assert potential_ngh_2.index in ngh_index_list, "potential_ngh_2 is not in cell_1 neighbors"


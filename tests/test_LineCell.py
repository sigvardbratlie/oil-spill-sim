import sys
sys.path.append("..")
import pytest
from src.mesh import Meshgrid
from src.meshObjects import LineCell,Point
import tomllib
import numpy as np
from pathlib import Path

@pytest.fixture
def test_linecell_list():
    path = Path(".") / 'config/input.toml'
    with path.open(mode='rb') as fp:
        config = tomllib.load(fp)
    mesh = Meshgrid(config)
    linecell_list = []
    for cell_index in range(178): # 178 is the number of linecells
        linecell_list.append(mesh(cell_index))
    return linecell_list


def test_static_attribute(test_linecell_list):
    """
    Test if the linecell has the correct static attributes(type,amount,area,velocity) and their values
    """
    expected_attributes = {
    "type": "LineCell",
    "amount": 0,
    "area": None,
    "velocity": tuple((0,0))}
    for cell_index in range(len(test_linecell_list)):
        cell_1 = test_linecell_list[cell_index]
        for attr, value in expected_attributes.items():
            assert hasattr(cell_1, attr), f"The linecell doesn't have {attr} attribute"
            assert getattr(cell_1, attr) == value, f"The linecell {attr} attribute has wrong value"

def test_dynamic_attribute_exist(test_linecell_list):
    """
    Test if all the linecell has the following three dynamic attributes
    """
    expected_attributes = ["points", "neighbors","centerpoint"]
    for cell_index in range(len(test_linecell_list)):
        cell_1 = test_linecell_list[cell_index]
        for attr in expected_attributes:
            assert hasattr(cell_1, attr), f"The linecell doesn't have {attr} attribute"



def test_dynamic_attribute_points_1(test_linecell_list):
    """
    Test if the point attributes of all linecells are list structures
    """
    for cell_index in range(len(test_linecell_list)):
        cell_1 = test_linecell_list[cell_index]
        assert isinstance(cell_1.points,list), f"The points attribute is not a list"
 
def test_dynamic_attribute_points_2(test_linecell_list):
    """
    Test if the points attribute of all linecells has a length of 2
    """
    for cell_index in range(len(test_linecell_list)):
        cell_1 = test_linecell_list[cell_index]
        assert len(cell_1.points) == 2, f"The points attribute is not of length 2"

   
def test_dynamic_attribute_neighbors_structure(test_linecell_list):
    """
    Test if the neighbors attributes of all linecells are list structures
    """
    for cell_index in range(len(test_linecell_list)):
        cell_1 = test_linecell_list[cell_index]
        assert isinstance(cell_1.neighbors,list), f"The neighbors attribute is not a list"
    
    
def test_dynamic_attribute_centerpoint_structure(test_linecell_list):
    """
    Test if the centerpoint attributes of all linecells are tuple structures
    """
    for cell_index in range(len(test_linecell_list)):
        cell_1 = test_linecell_list[cell_index]
        assert isinstance(cell_1.centerpoint,tuple), f"The centerpoint attribute is not a tuple"

    
@pytest.fixture
def test_state_xy():
    X = [np.float64(0.01999999999996237), np.float64(0.03999999999992186)]
    Y = [np.float64(0.0), np.float64(0.0)]
    return X,Y

@pytest.fixture
def test_state_linecells(test_state_xy):
    x,y = test_state_xy
    points = []
    for i,(X,Y) in enumerate(zip(x,y)):
        points.append(Point(i,X,Y))
        print(points)
    return LineCell(1,points)

def test_method_centerpoint(test_state_xy, test_state_linecells):
    """
    Test if the specific linecell has the correct centerpoint when using the calculate_centerpoint function
    """
    cell_1 = test_state_linecells
    x, y = test_state_xy
    xc = 0
    yc = 0
    for X,Y in zip(x,y):
        xc += X / len(x)
        yc += Y / len(y)
    res = cell_1.calculate_centerpoint()
    assert np.allclose(res,(xc,yc)), 'wrong output'


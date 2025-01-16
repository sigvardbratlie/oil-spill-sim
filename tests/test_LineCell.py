import sys
sys.path.append("..")
import pytest
from src.mesh import Meshgrid
from src.meshObjects import LineCell,Point
from config import Presets
import tomllib
import numpy as np
from pathlib import Path


@pytest.fixture
def test_linecell_sample():
    filename = 'input'
    path = Path(".") / 'config' /(filename + '.toml')
    with path.open(mode='rb') as fp:
        cfg = tomllib.load(fp)
    cfg['path'] = filename
    cfg = Presets(cfg)
    mesh = Meshgrid(cfg)
    return mesh(1)

def test_attribute_exist(test_linecell_sample):
    """
    Test if the linecell has the following attributes
    """
    expected_attributes = ["type", "amount", "area", "velocity", "points", "neighbors","centerpoint"]
    for attr in expected_attributes:
        assert hasattr(test_linecell_sample, attr), f"The linecell doesn't have {attr} attribute"

def test_static_attribute_value(test_linecell_sample):
    """
    Test if the linecell has the correct static attributes values
    """
    expected_attributes = {
    "type": "LineCell",
    "amount": 0,
    "area": None,
    "velocity": tuple((0,0))
    }
    for attr,value in expected_attributes.items():
        assert getattr(test_linecell_sample, attr) == value , f"The linecell doesn't have the correct values for {attr} attribute"

def test_dynamic_attribute_points_structor(test_linecell_sample):
    """
    Test if the point attributes of linecell are list structures
    """
    assert isinstance(test_linecell_sample.points,list), f"The points attribute is not a list"
 
def test_dynamic_attribute_points_len(test_linecell_sample):
    """
    Test if the points attribute of linecell has a length of 2
    """
    assert len(test_linecell_sample.points) == 2, f"The points attribute is not of length 2"

   
def test_dynamic_attribute_neighbors_structure(test_linecell_sample):
    """
    Test if the neighbors attributes of the linecell are list structures
    """
    assert isinstance(test_linecell_sample.neighbors,list), f"The neighbors attribute is not a list"
    
    
def test_dynamic_attribute_centerpoint_structure(test_linecell_sample):
    """
    Test if the centerpoint attributes of the linecell are tuple structures
    """
    assert isinstance(test_linecell_sample.centerpoint,tuple), f"The centerpoint attribute is not a tuple"

    
@pytest.fixture
def test_state_xy():
    X = [np.float64(0.01999999999996237), np.float64(0.03999999999992186)]
    Y = [np.float64(0.0), np.float64(0.0)]
    return X,Y

def test_method_centerpoint(test_state_xy, test_linecell_sample):
    """
    Test if the linecell has the correct centerpoint when using the calculate_centerpoint function
    """
    cell_1 = test_linecell_sample
    x, y = test_state_xy
    xc = 0
    yc = 0
    for X,Y in zip(x,y):
        xc += X / len(x)
        yc += Y / len(y)
    res = cell_1.calculate_centerpoint()
    assert np.allclose(res,(xc,yc)), 'The output is wrong'


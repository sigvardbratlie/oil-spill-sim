import sys
sys.path.append("..")
import pytest
from src.meshObjects import CellFactory, TriangleCell, LineCell,Point
import numpy as np


# test the constructor
@pytest.mark.parametrize('kind, classtype',
                         [('triangle', TriangleCell),
                          ('line', LineCell)])
def test_CF_constructor(kind, classtype):
    '''
    Test the constructor of CellFactory
    CF should be instantiated with TriangleCell and LineCell
    registered.
    '''
    cf = CellFactory()
    assert cf._kind[kind] == classtype

# setup points attributes with random components
def points(num):
    '''method to create a list of Point objects'''
    np.random.seed(42)
    idx = np.random.randint(0, 9, (5,1))
    coordinates = np.random.random((5,2))
    points = [Point(i,x,y) for i,x,y in np.hstack((idx, coordinates))]
    return np.random.choice(points, num)

# test the call method
@pytest.mark.parametrize("kind, index, points_list, ex_instance",
                         [("triangle", 0, points(3), TriangleCell),
                          ("line", 0, points(2), LineCell)])
def test_cell_factory(kind, index, points_list, ex_instance):
    '''
    Test the call method. Should return registered type
    to be instantiated
    '''
    cf = CellFactory()
    cell = cf(kind, index, points_list)
    assert isinstance(cell, ex_instance)


# fixture for testing of register method
@pytest.fixture
def emptyCF():
    '''Create a CF object with no types registered'''
    cf = CellFactory()
    cf._kind = {} # remove registered types in contructor
    return cf

@pytest.mark.parametrize("name, classtype",
                         [('array', np.ndarray),
                          ('line', LineCell),
                          ('triangle', TriangleCell)])
def test_cf_register(name, classtype, emptyCF):
    '''Test register method of CellFactory'''
    emptyCF.register(name, classtype)
    assert emptyCF._kind[name] == classtype

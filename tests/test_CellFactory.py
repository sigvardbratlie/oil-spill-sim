import sys
sys.path.append("..")
import pytest
from src.meshObjects import CellFactory, TriangleCell, LineCell,Point
import numpy as np

@pytest.fixture
def cell_factory():
    """
    Fixture to create and set up a CellFactory instance with registered cell types.

    """
    cf = CellFactory()
    cf.register("triangle", TriangleCell)
    cf.register("line", LineCell)
    return cf

@pytest.fixture(scope='module')
def test_state_line_xy():
    X = [np.float64(0.01999999999996237), np.float64(0.03999999999992186)]
    Y = [np.float64(0.0), np.float64(0.0)]
    return X,Y

@pytest.fixture(scope='module')
def test_state_triangle_xy():
    X = [np.float64(0.3569133451851231),
    np.float64(0.3759861474357279),
    np.float64(0.3622430440970442)]
    Y = [np.float64(0.4485395032346954),
    np.float64(0.45370435354317),
    np.float64(0.4681511010504064)]
    return X,Y

@pytest.fixture(scope='module')
def test_state_linepoints(test_state_line_xy):
    x,y = test_state_line_xy
    points = []
    for i,(X,Y) in enumerate(zip(x,y)):
        points.append(Point(i,X,Y))
    return points

@pytest.fixture(scope='module')
def test_state_Trianglepoints(test_state_triangle_xy):
    x,y = test_state_triangle_xy
    points = []
    for i,(X,Y) in enumerate(zip(x,y)):
        points.append(Point(i,X,Y))
    return points

@pytest.mark.parametrize("kind, index, points_fixture, expected_instance",
                         [("triangle", 452, 'test_state_Trianglepoints', TriangleCell),
                          ("line", 1, 'test_state_linepoints', LineCell)])

def test_cellfactory_instance(cell_factory, kind, index, points_fixture, expected_instance, request):
    points = request.getfixturevalue(points_fixture)
    cell = cell_factory(kind, index, points)
    assert isinstance(cell, expected_instance)

import sys
sys.path.append("..")
import pytest
from src.meshObjects import CellFactory, TriangleCell, LineCell,Point
import numpy as np

@pytest.fixture
def cell_factory():
    """
    Fixture to create and set up a CellFactory instance with registered cell types.

    This fixture initializes a cellFactory and registers the 'triangle' and 'line'
    cell types to their respective classes.
    
    Returns:
        CellFactory: An instance of CellFactory with registered cell types.

    """
    cf = CellFactory()
    cf.register("triangle", TriangleCell)
    cf.register("line", LineCell)
    return cf

@pytest.fixture
def test_state_linepoints():
    """
    Fixture to create a list of two point objects that construct a linecell instance

    Returns:
        Points: An list of points instance
    """
    X = [np.float64(0.01999999999996237), np.float64(0.03999999999992186)]
    Y = [np.float64(0.0), np.float64(0.0)]
    points = []
    for i,(x,y) in enumerate(zip(X,Y)):
        points.append(Point(i,x,y))
    return points

@pytest.fixture
def test_state_Trianglepoints():
    """
    Fixture to create a list of three point objects that construct a trianglecell instance

    Returns:
        Points: An list of points instance
    """
    X = [np.float64(0.3569133451851231),
    np.float64(0.3759861474357279),
    np.float64(0.3622430440970442)]
    Y = [np.float64(0.4485395032346954),
    np.float64(0.45370435354317),
    np.float64(0.4681511010504064)]
    points = []
    for i,(x,y) in enumerate(zip(X,Y)):
        points.append(Point(i,x,y))
    return points


@pytest.mark.parametrize("cell_type, index, points_fixture, expected_instance",
                         [("triangle", 452, 'test_state_Trianglepoints', TriangleCell),
                          ("line", 1, 'test_state_linepoints', LineCell)])


def test_cellfactory_instance(cell_factory, cell_type, index, points_fixture, expected_instance, request):
    """
    Test that the CellFactory creates instances of the correct type based on cell_type.

    This test uses the cell_factory fixture to obtain a pre-configured CellFactory
    instance. It verifies that the factory creates a cell instance of the correct class
    (triangle or line) as specified by the cell_type input.

    Parameters:
    - cell_factory (CellFactory): A fixture providing a CellFactory instance.
    - points_fixture: The name of the fixture that provides the points used to create the cell. 
    - index(int): The index of the cell to be created.
    - cell_type (str): The type of cell to be created ('triangle' or 'line').
    - expected_instance (type): The expected class type of the created cell instance.
    - request: (FixtureRequest): A pytest built-in fixture that allows dynamic access to other fixtures using `request.getfixturevalue`.

    Assertions:
    - The test asserts that the created cell is an instance of the expected_class.
    """
    points = request.getfixturevalue(points_fixture)
    cell = cell_factory(cell_type, index, points)
    assert isinstance(cell, expected_instance)

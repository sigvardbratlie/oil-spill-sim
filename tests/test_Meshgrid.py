import sys
sys.path.append("..")
import pytest
import numpy as np
from src.mesh import Meshgrid
from src.meshObjects import TriangleCell,LineCell
from config.settings import fishing_zone
from pathlib import Path
import meshio
import toml
from collections.abc import Iterable

@pytest.fixture(scope='module')
def test_state():
    config = toml.load('./config/input.toml')
    mesh = Meshgrid(config)
    return mesh


def test_call(test_state):
    res_1 = test_state(1)
    res_2 = test_state(452)
    assert isinstance(res_1,LineCell),'Not an LineCellClass'
    assert isinstance(res_2,TriangleCell),'Not an TriangleCelllass'

def test_iter(test_state):
    iterator = iter(test_state)
    assert isinstance(next(iterator),LineCell),'First value is not an LineCell'
    assert isinstance(next(iterator),LineCell),'Second value is not an LineCell'

def test_is_iterable(test_state):
    assert isinstance(test_state, Iterable), "Object is not an iterable"


def test_get_plot_data(test_state):
    x, y, cells, amount = test_state.get_plot_data()
    assert isinstance(x,np.ndarray), 'x is not an numpy array'
    assert isinstance(y,np.ndarray), 'y is not an numpy array'
    assert isinstance(cells,list), 'cells is not an list'
    assert isinstance(amount,list), 'amount is not an list'
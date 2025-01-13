import sys
sys.path.append("..")
import pytest
import numpy as np
from src.mesh import Meshgrid
from src.meshObjects import TriangleCell,LineCell
from pathlib import Path
import tomllib
from collections.abc import Iterable

@pytest.fixture(scope='module')
def test_state():
    path = Path(".") / 'config/input.toml'
    with path.open(mode='rb') as fp:
        config = tomllib.load(fp)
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
    assert all(amt > 0 for amt in amount), 'The value in amount list is not greater than 0'

def test_step(test_state):
    for deltatime in (0.003,0.0049,0.005):
        test_state.step(deltatime)
        print(deltatime)
        assert all(cell.amount >= 0 for cell in test_state), 'when deltatime is {deltatime} The value in amount list is not greater than 0'

def test_save_current_state(test_state):
    test_state.save_current_state('test.txt')
    with open('test.txt', 'r') as file:
        data = file.read()
    assert data, 'The file is empty'


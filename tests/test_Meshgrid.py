import sys
sys.path.append("..")
import pytest
import numpy as np
from src.mesh import Meshgrid
from src.meshObjects import TriangleCell,LineCell
from pathlib import Path
import tomllib
from src.config import Presets
from collections.abc import Iterable

@pytest.fixture(scope='module',params=[(0.35,0.45),
                                       (0.0,0.0),
                                    #    (-0.2,0.9),
                                    #    (-0.5,-0.3),
                                       (0.6,-0.1)])
def test_state(request):
    '''
    Fixture for Meshgrid. All tests are run for different starting points.
    '''
    filepath = 'video1'
    path = Path(".") / 'examples' / (filepath + '.toml')
    with path.open(mode='rb') as fp:
        cfg = tomllib.load(fp)
    cfg['path'] = filepath
    cfg = Presets(cfg)
    cfg._startPoint = request.param
    mesh = Meshgrid(cfg)
    return mesh

def test_call_linecell(test_state):
    '''test that the call function on Meshgrid returns the correct Cell class'''
    res = test_state(1)
    assert isinstance(res,LineCell),'Not an LineCellClass'

def test_call_tricell(test_state):
    '''test that the call function on Meshgrid returns the correct Cell class'''
    res = test_state(452)
    assert isinstance(res,TriangleCell),'Not an TriangleCelllass'

def test_iter(test_state):
    '''test that Meshgrid iteration gives Cell classes'''
    iterator = iter(test_state)
    assert isinstance(next(iterator),LineCell),'First value is not an LineCell'
    assert isinstance(next(iterator),LineCell),'Second value is not an LineCell'

def test_is_iterable(test_state):
    '''test that Meshgrid instance is an iterable'''
    assert isinstance(test_state, Iterable), "Object is not an iterable"

def test_get_plot_data(test_state):
    '''test that the get_plot_data function returns a tuple'''
    res = test_state.get_plot_data()
    assert isinstance(res,tuple), 'cells is not an list'

def test_get_plot_data_amount(test_state):
    '''test that the get_plot_data function returns a list of amounts'''
    _, _, _, amount = test_state.get_plot_data()
    assert isinstance(amount,list), 'The amount variabel is not a list'

def test_get_plot_data_x(test_state):
    '''test that the get_plot_data function returns an array of x values'''
    x, _, _, _ = test_state.get_plot_data()
    assert isinstance(x,np.ndarray), 'x is not an numpy array'

def test_get_plot_data_y(test_state):
    '''test that the get_plot_data function returns an array of y values'''
    _, y, _, _ = test_state.get_plot_data()
    assert isinstance(y,np.ndarray), 'y is not an numpy array'

def test_get_plot_data_cells(test_state):
    '''test that the get_plot_data function returns an list of cells'''
    _, _, cells, _ = test_state.get_plot_data()
    assert isinstance(cells,list), 'cells is not an list'

def test_step(test_state):
    """
    using the 452 cell to check if the amount is updated after the step function is called
    """
    deltatime = 0.001
    initial_amount = test_state(452).amount
    test_state.step(deltatime)
    updated_amount = test_state(452).amount
    assert all(cell.amount >= 0 for cell in test_state), 'when deltatime is {deltatime} The value in amount list is not greater than 0'
    assert updated_amount != initial_amount, 'The amount is not updated'

def test_save_current_state(test_state):
    '''test that the data is written to save_state_file'''
    test_state.save_current_state('test.txt')
    with open('saved_states/test.txt', 'r') as file:
        data = file.read()
    assert data, 'The file is empty'

def test_load_state(test_state):
    '''test that the program loades the saved_state file and updates the amounts'''
    prior_amount = test_state(452).amount
    test_state.load_state('saved_states/video1.txt')
    post_amount = test_state(452).amount
    assert prior_amount != post_amount, 'the amount of the value has not changed'

def test_total_amount(test_state):
    """
    test that the total amount in the AOI is calculated and is greater than 0
    """
    test_state.calc_total_amount()
    assert test_state.total_amount>=0, 'The total amount in the AOI is not calculated'

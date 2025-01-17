import sys
sys.path.append("..")
import os
import pytest
from pathlib import Path
from src.solver import Solver
from src.config import Presets
from src.logger import Logger
from src.mesh import Meshgrid
import tomllib

@pytest.fixture()
def test_state():
    '''
    Fixture for Solver.
    '''
    tomlname = 'input'
    path = Path(".") / 'examples' / (tomlname + '.toml')
    with path.open(mode='rb') as fp:
        cfg = tomllib.load(fp)
    cfg['path'] = tomlname
    cfg = Presets(cfg)
    
    return Solver(cfg, Logger("test_solver",'test_solver.log'))


def test_constructor_logger(test_state):
    assert isinstance(test_state._logger,Logger), "The logger attribute is not a Logger class object"


def test_constructor_mesh(test_state):
    assert isinstance(test_state._mesh,Meshgrid), "The mesh attribute is not a Meshgrid class object"


def test_constructor_cfg(test_state):
    assert isinstance(test_state._cfg,Presets), "The cfg attribute is not a Presets class object"

def test_set_output_folder(test_state):
    abs_path = Path.cwd()
    path = os.path.join(abs_path,'output','input')
    assert Path(path) == Path((test_state._set_output_folder("output"))), "The output folder doesn't not correctly created"

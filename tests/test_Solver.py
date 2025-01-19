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
import matplotlib
import matplotlib.pyplot as plt
from src.helperfunctions import linspace

@pytest.fixture()
def test_state():
    '''
    Fixture for Solver class.
    '''
    tomlname = 'video1'
    path = Path(".") / 'examples' / (tomlname + '.toml')
    with path.open(mode='rb') as fp:
        cfg = tomllib.load(fp)
    cfg['path'] = tomlname
    cfg = Presets(cfg)
    
    return Solver(cfg, Logger("test_solver",'test_solver.log'))


def test_constructor_logger(test_state):
    '''Test if the logger attribute is created successfully'''
    assert isinstance(test_state._logger,Logger), "The logger attribute is not a Logger class object"


def test_constructor_mesh(test_state):
    '''Test if the mesh attribute is created successfully'''
    assert isinstance(test_state._mesh,Meshgrid), "The mesh attribute is not a Meshgrid class object"


def test_constructor_cfg(test_state):
    '''Test if the cfg attribute is created successfully'''
    assert isinstance(test_state._cfg,Presets), "The cfg attribute is not a Presets class object"

def test_set_output_folder(test_state):
    '''Test if the output folder is created correctly'''
    abs_path = Path.cwd()
    path = os.path.join(abs_path,'output','input')
    assert Path(path) == Path((test_state._set_output_folder("output"))), "The output folder doesn't not correctly created"

@pytest.fixture()
def test_state_plot(test_state):
    '''Fixture for Solver class plot.'''
    x2 = linspace(0, 0.7, 100)
    y2 = []
    for _ in x2:
            y2.append(test_state._mesh.total_amount)
            test_state._mesh.step(test_state._cfg.dt)
    print(len(x2))
    print(len(y2))
    return test_state.plot(x2, y2)

def test_plot_instance(test_state_plot):
    fig = test_state_plot
    assert isinstance(fig, plt.Figure), "The result is not a Figure instance"
    

def test_plot_axes(test_state_plot):
    fig = test_state_plot
    assert len(fig.axes) == 3, f"Expected 3 Axes, but got {len(fig.axes)}"

def test_plot_axes0(test_state_plot):
    fig = test_state_plot
    ax0 = fig.axes[0]
    assert len(ax0.collections) > 0, "First subplot has no collections"

def test_plot_axes1(test_state_plot):
    fig = test_state_plot
    ax1 = fig.axes[1]
    assert ax1.title.get_text() == 'Amount in AoI, over time', "Second subplot title is incorrect"

def test_plot_axes2(test_state_plot):
    fig = test_state_plot
    ax2 = fig.axes[2]
    assert ax2.get_label() == '<colorbar>', "Third Axes is not a colorbar"

def test_solve(test_state):
    test_state.solve()
    abs_path = Path.cwd()
    path = os.path.join(abs_path,'output','video1','video1.png')
    assert Path(path).exists(), f"File {path} does not exist"


def test_animation(test_state):
    test_state.animate()
    abs_path = Path.cwd()
    path = os.path.join(abs_path,'output','video1','video1.mp4')
    assert Path(path).exists(), f"File {path} does not exist"


def test_load_state(test_state):
    test_state.load_state()
    abs_path = Path.cwd()
    path = os.path.join(abs_path,'saved_states','video1','video1.mp4')
    assert Path(path).exists(), f"File {path} does not exist"

def test_save_mesh(test_state):
    test_state.save_mesh()
    abs_path = Path.cwd()
    path = os.path.join(abs_path,'saved_states','video1.txt')
    assert Path(path).exists(), f"File {path} does not exist"

# def ltest_load_state(self):
#     abs_path = Path.cwd()
#     path = os.path.join(abs_path,'saved_states','video1.txt')
#     path.rmdir()
#     test_state.load_state()

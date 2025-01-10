import sys
sys.path.append("..")
import pytest
import numpy as np
from src.mesh import Meshgrid
from src.meshObjects import TriangleCell
from pathlib import Path

@pytest.fixture(scope='module')
def test_state():
    # path = Path()
    return Meshgrid("resources/bay.msh")

def test_call(test_state):
    res = test_state(452)
    assert isinstance(res,TriangleCell),'Not an TriangleClass'



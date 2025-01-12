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

def test_linecell_attribute(test_state):
    cell_1 = test_state(1)
    expected_attributes = {
        "type": "LineCell",
        "index": 1,
        "centerpoint": (np.float64(0.029999999999942115), np.float64(0.0)),
        "amount": 0,
        "area": None,
        "velocity": tuple((0,0))
    }

    for attr, value in expected_attributes.items():
        assert hasattr(cell_1, attr), f"The linecell doesn't have {attr} attribute"
        assert getattr(cell_1, attr) == value, f"The linecell {attr} attribute has wrong value"


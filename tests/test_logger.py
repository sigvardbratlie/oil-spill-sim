from src.logger import Logger
from pathlib import Path
import pytest

@pytest.fixture(scope='module')
def test_state():
    loggername = 'test_logname'
    filepath = 'log.txt'
    return Logger(loggername,filepath)

def test_constructor_path(test_state):
    path = Path.cwd() / 'logfiles' / 'log.txt'
    assert test_state._path == path,'path not correctly initialized'

def test_constructor_level(test_state):
    assert test_state._logger.level == 10,'level not correct'

def test_constructor_logger_name(test_state):
    assert test_state._logger.name == 'test_logname', 'logger name not correctly initialized'

def test_constructor_logger_handlers(test_state):
    assert len(test_state._logger.handlers) == 2, 'handler not correctly initialized'

def test_create_log_folder(test_state):
    res = test_state._create_log_folder()
    assert res.exists(),'log folder not created'

import pytest 
from src.config import *
tomllib

@pytest.fixture(scope='module')
def test_state():
    return All()

@pytest.fixture(scope='module')
def test_state_preset():
    folder_path = 'examples'
    file_name = 'video1.toml'
    path = Path().cwd() / folder_path / file_name
    with open(path,'rb') as f:
        cfg = tomllib.load(f)
    cfg['logName'] = 'input.lg' #changes to an incorrect suffix to test inconsitancyCheck
    cfg['path'] = file_name
    return Presets(cfg)

def test_all(test_state):
    assert isinstance(test_state._configs[0],Presets), 'the elements in config attribute is not of type "Presets"'

def test_infolder():
    inf = InFolder('examples')
    assert len(inf._configs)>0,'no config files read in'

def test_file():
    f = File('examples/video1.toml')
    assert f._configs,'no configuration read in'

def test_all_paths(test_state):
    assert len(test_state._configs) == len(test_state._paths), 'the number of filepaths are different from the number of Preset intances'

def test_start_point(test_state):
    cfg = test_state._configs[0]
    assert len(cfg.startPoint)==2, 'startpoint with wrong format'


def test_fishing_inconsitancy_path(test_state_preset):
    test_state_preset._inconsistancyCheck()
    assert Path(test_state_preset.logName).suffix == '.log', 'fishing area with wrong format'

# def test_fishing_inconsitancy_dt(test_state_preset):
#     test_state_preset._dt = 2
#     with pytest.raises(ImportError):
#         test_state_preset._inconsistancyCheck()

def test_fishing_inconsitancy_restartfile(test_state_preset):
    test_state_preset._tStart = 0.5 #changes to an incorrect suffix to test inconsitancyCheck
    test_state_preset._restartFile = None
    test_state_preset._tEnd = 1
    with pytest.raises(ImportError):
        test_state_preset._inconsistancyCheck()

def test_fishing_inconsitancy_starttime(test_state_preset):
    test_state_preset._tStart = 2 #changes to an incorrect suffix to test inconsitancyCheck
    test_state_preset._restartFile = 'input.txt'
    test_state_preset._tEnd = 1
    with pytest.raises(ImportError):
        test_state_preset._inconsistancyCheck()

def test_assert_values(test_state_preset):
    with pytest.raises(AssertionError):
        test_state_preset._assert_value(0.0,str)

def test_check_inputs_startPoint(test_state_preset):
    test_state_preset._startPoint = 0
    with pytest.raises(AssertionError):
        test_state_preset._check_inputs()

def test_check_file_error():
    with pytest.raises(FileNotFoundError):
        File('non_existing')

def test_check_file_error():
    file = File('input.toml')
    assert file._configs[0].tomlPath == 'DEMONSTRATION.toml' , 'check_file with input.toml does not assign default values from Preset'




    



    






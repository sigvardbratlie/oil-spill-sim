import tomllib
from pathlib import Path

class Presets:
    '''
    Class to represent all configurations to be 
    used in the Solver.

    Default values are provided.

    Instantiation will check for inconsistancies.
    Raises ImportError
    '''
    def __init__(self, cfg:dict):
         # SETTINGS
        self._tStart = cfg.get('settings', {}).get('tStart', 0.0)#
        self._nSteps= cfg.get('settings', {}).get('nSteps', 50) #
        self._tEnd = cfg.get('settings', {}).get('tEnd', 0.0) #
        
        
        # GEOMETRY
        self._geometry = cfg.get('geometry', {})
        self._meshName = cfg.get('geometry', {}).get('meshName', 'bay.msh')
        self._startPoint = cfg.get('geometry', {}).get('start_point', [0.35, 0.45])
        self._borders = cfg.get('geometry', {}).get('borders', [[0.0, 0.45], [0.0, 0.2]])

        # IO setup
        self._writeFrequency = cfg.get('IO', {}).get('writeFrequecy', 0)
        self._save = cfg.get('IO', {}).get('save', False)
        self._logName = cfg.get('IO', {}).get('logName', 'logfile.log')
        self._restartFile = cfg.get('IO', {}).get('restartFile', False)
        self._cmap = cfg.get('IO', {}).get('cmap', 'viridis')
        
        # custom
        self._tomlPath = cfg.get('path', 'DEMONSTRATION.toml') # get the filepath for TOML
        self._tomlName = self._tomlPath.split('.')[0]
        self._demo = cfg.get('demo', False)

        # check for inconsistancies
        self._check_inputs()
        self._inconsistancyCheck()

        self._dt = round((self._tEnd - self._tStart) / self._nSteps, 3)

    def _inconsistancyCheck(self):
        '''
        Runs basic validation of some configuration parameters
        Raises FileNotFoundError is .msh filepath is incorrect,
        ImportError if writeFrequency > 0 and no restartFile provided,
        ImportError if tStart > tEnd.
        '''
        if '.log' not in self.logName:
            self._logName = self.logName.split('.')[0] + '.log'

        path = Path.cwd() / f'{self.meshName}'
        if not path.is_file():
            raise FileNotFoundError(
                f'The file {path} does not seem to exist.\n'\
                    f'Please provide correct path to .msh file')
            
        if self._tStart and not self._restartFile:
            raise ImportError(
                f'Inconsitancy in TOML config {self._tomlName}.\n'\
                    'If tStart > 0, a file to load '\
                        'must be provided with: restartFile = Path')

        if self._tStart > self._tEnd:
            raise ImportError(
                f'Inconsistant TOML file {self.tomlPath}\n'\
                    f'tStart can not be larger than tEnd')
        
            
    def _assert_value(self, value, *types):
        '''
        Generic method to assert type correctness
        Params:
            value: variable to check
            *types: allowed types
        Raises
            AssertionError if type(value) not in types
        '''
        er = f'Incorrect type in user set configuration.\n' \
                f'type(<{value}>) not in {types}'
        assert type(value) in types, er

    def _check_inputs(self):
        '''
        method to validate that the config parameters
        are of the correct type
        '''
        # settings
        self._assert_value(self._tStart, float, int)
        self._assert_value(self._tEnd, float, int)
        self._assert_value(self._nSteps, int)
        
        # geometry
        self._assert_value(self._meshName, str)
        self._assert_value(self._startPoint, list)
        for elem in self._startPoint:
            self._assert_value(elem, float, int)
        
        self._assert_value(self.borders, list)
        for x in self.borders:
            self._assert_value(x, list)
            for elem in x:
                self._assert_value(elem, float, int)
        
        # IO
        self._assert_value(self._writeFrequency, int)
        self._assert_value(self._save, bool)
        self._assert_value(self._logName, str)
        if self.restartFile:
            self._assert_value(self._restartFile, str)
        self._assert_value(self._cmap, str)
        
        
        # custom
        self._assert_value(self._tomlName, str)
        self._assert_value(self._tomlPath, str)
        self._assert_value(self._demo, bool)
        

    def __str__(self):
        return f'Config,{self._tomlName}'
    
    def __repr__(self):
        return self.__str__()
    
    def __iter__(self):
        '''method to iterate over self, returning only the properties'''
        attr = {a: eval(f'self.{a}') 
                for a in dir(self) if '_' not in a}
        
        return iter(attr.items())

    # settings
    @property
    def tStart(self):
        return self._tStart
        
    @property
    def nSteps(self):
        return self._nSteps
    
    @property
    def tEnd(self):
        return self._tEnd
    
    @property
    def dt(self):
        return self._dt
    
    # Geometry
    @property
    def meshName(self):
        return self._meshName
    
    @property
    def startPoint(self):
        return self._startPoint
    
    @property
    def borders(self):
        return self._borders
    
    @property
    def geometry(self):
        return self._geometry

    # IO
    @property
    def wF(self):
        return self._writeFrequency
    
    @property
    def save(self):
        return self._save
    
    @property
    def restartFile(self):
        return self._restartFile
    
    @property
    def cmap(self):
        return self._cmap
    
    @property
    def logName(self):
        return self._logName
    
    @property
    def tomlPath(self):
        return self._tomlPath
    
    @property
    def tomlName(self):
        return self._tomlName
    
    @property
    def demo(self):
        return self._demo
    

class Cfg:
    '''Base class for a Configuration Container'''
    def __init__(self):
        self._paths = []
        self._configs = []
    
    def load_tomls(self):
        '''
        Method to load all .toml files in _paths container, 
        pass the resulting dictiorary to a Presets
        object, and add the Presets object to _configs container'''
        for path in sorted(self._paths):
            with path.open(mode='rb') as fp:
                cfg = tomllib.load(fp)
                cfg['path'] = path.name

                self._configs.append(Presets(cfg))
    
    def not_found(self):
        raise FileNotFoundError(
            'No TOML files in specified folder'
        )

    def __iter__(self):
        return iter(self._configs)


class All(Cfg):
    '''Container for all TOML configurations within root tree
    Searches recursively within root tree.
    Raises ImportError if no .toml files are found'''
    def __init__(self):
        super().__init__()
        
        self._paths = [
            path for path in Path().cwd().rglob('**/*.toml')
            if r'/.' not in str(path)
            ]
        
        self._paths or self.not_found()
        
        self.load_tomls()



class InFolder(Cfg):
    '''Container for all TOML configurations in specified folder
    Param: folderpaht
    Searches for all .toml files within given folder
    Raises ImportError if no files are found'''
    def __init__(self, folderpath):
        super().__init__()
        
        # 2do: handle this if 'folderpath' is absolute and/or relative
        self._paths = [
            path for path in Path().cwd().rglob('**/*.toml')
            if path.parent.name.lower() == folderpath.lower()
            ]
        
        self._paths or self.not_found()

        self.load_tomls()
        


class File(Cfg):
    '''Container for configuration in specified TOML file
    Param: filepath
    Loads .toml file given in filepath
    Raises ImportError if not found'''
    def __init__(self, filepath):
        super().__init__()

        self.check_file(filepath)

    def check_file(self, filepath):
        path = Path.cwd() / filepath
        
        # .toml file is found
        if path.is_file():
            self._paths = [path]
            self.load_tomls()
        
        # no default file (input.toml) in root:
        elif filepath == 'input.toml':
            self._configs = [Presets({'demo': True})]
            return

        # request file does not exist
        else:
            raise FileNotFoundError(
                f'The requested file "{path.name}" does not exist in directory {path.parent}'
            )


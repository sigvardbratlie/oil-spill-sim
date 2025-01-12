# handle earlier python versions
try:
    import tomllib
except ModuleNotFoundError:
    # import tomli as tomllib
    pass

from pathlib import Path

presets = []


for path in Path(__file__).parent.glob('*.toml'):
    with path.open(mode='rb') as fp:
        value = tomllib.load(fp)
        presets.append(value)


class Cfg:
    def __init__(self):
        self._paths = []
        self._configs = []
    
    def load_tomls(self):
        for path in self._paths:
            with path.open(mode='rb') as fp:
                value = tomllib.load(fp)
                self._configs.append(value)

    def __iter__(self):
        return iter(self._configs)


class All(Cfg):
    def __init__(self):
        super().__init__()
        
        self._paths = [
            path for path in Path().cwd().rglob('**/*.toml')
            if r'/.' not in str(path)
            ]
        
        self.load_tomls()


class InFolder(Cfg):
    def __init__(self, folderpath):
        super().__init__()
        
        # 2do: handle this if 'folderpath' is absolute and/or relative
        self._paths = [
            path for path in Path().cwd().rglob('**/*.toml')
            if path.parent.name.lower() == folderpath.lower()
            ]
        
        self._paths or self.not_found()

        self.load_tomls()
        
    def not_found(self):
        raise FileNotFoundError(
            'No TOML files in specified folder'
        )


class File(Cfg):
    def __init__(self, filepath):
        super().__init__()
        path = Path.cwd() / filepath
        
        if path.is_file():
            self._paths = [path]
        else:
            raise FileNotFoundError(
                f'The required file "{filepath}" does exist in directory {path.parent}'
            )
        
        self.load_tomls()


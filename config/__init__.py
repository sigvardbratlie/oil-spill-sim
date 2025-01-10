# handle earlier python versions
try:
    import tomllib
except ModuleNotFoundError:
    # import tomli as tomllib
    pass

import pathlib
import argparse

# implement argparse here, -specific file or --find-all

presets = []

for path in pathlib.Path(__file__).parent.glob('*.toml'):
    key = path.name.split('.')[0]
    with path.open(mode='rb') as fp:
        value = tomllib.load(fp)
        # presets.append(exec(f'{key} = {value}'))
        presets.append(value)


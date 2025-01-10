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
    with path.open(mode='rb') as fp:
        value = tomllib.load(fp)
        presets.append(value)


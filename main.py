#!.venv/bin/python
import argparse
import config
from src.solver import Solver
from src.logger import Logger


class Main:
    def __init__(self):
        self._args = None
        self._parse_args()

    def _parse_args(self):
        parser = argparse.ArgumentParser()
        group = parser.add_mutually_exclusive_group(required=False)

        # this will find all toml files in project_folder tree
        group.add_argument('-a', '--find_all', action='store_true')

        # unless folder name is provided as well
        group.add_argument('-f', '--folder', nargs=1)

        # or a specific file path is provided
        # the program should default to read 'input.toml'
        group.add_argument('-c', '--config_file', nargs=1, default=['config/input.toml'])
        
        # option to save state after run()
        parser.add_argument('-s', '--save', action='store_true', default=False)
        
        self._args = parser.parse_args()

    def run(self):
        if self._args.find_all:
            for cfg in config.All():
                Solver(cfg).run(self._args.save)

        elif self._args.folder:
            for cfg in config.InFolder(self._args.folder[0]):
                Solver(cfg).run(self._args.save)
        
        else:
            for cfg in config.File(self._args.config_file[0]):
                Solver(cfg).run(self._args.save)
        
        print('program successfully executed')


if __name__ == '__main__':
    main = Main()
    main.run()
    # print(main._args)
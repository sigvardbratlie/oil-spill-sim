#!.venv/bin/python
import argparse
import config
from src.solver import Solver
from src.logger import Logger


class Main:
    def __init__(self):
        self._parse_args()
        self._get_configs()

    def _parse_args(self):
        parser = argparse.ArgumentParser()
        group = parser.add_mutually_exclusive_group(required=False)

        # this will find all toml files in project_folder tree
        group.add_argument('-a', '--find_all',
                           action='store_true',
                           help='Search recursively and run all .toml files'
                           )

        # unless folder name is provided as well
        group.add_argument('-f', '--folder', nargs=1,
                           help='Run all .toml files in the given folder')

        # or a specific file path is provided
        # the program should default to read 'input.toml'
        group.add_argument('-c', '--config_file', nargs=1,
                           default=['config/input.toml'],
                           help='Runs specified .toml configuration')
        
        # option to save state after run()
        parser.add_argument('-s', '--save', action='store_true',
                            default=False,
                            help='Cache the end state of the mesh')
        
        self._args = parser.parse_args()

    def _get_configs(self):
        if self._args.find_all:
            self._configs = [cfg for cfg in config.All()]
        
        elif self._args.folder:
            folder = self._args.folder[0]
            self._configs = [cfg for cfg in config.Folder(folder)]

        else:
            filename = self._args.config_file[0]
            self._configs = [cfg for cfg in config.File(filename)]

    def _get_logger_names(self, cfg:dict):
        filename = cfg.get('logName',
                        cfg.get('name').replace('.toml', '.log'))
        loggername = cfg.get('name')
        
        if '.log' not in filename:
            filename = filename + '.log'

        return loggername, filename

    def run(self):
        self._get_configs()
        
        for cfg in self._configs:
            # setup logger
            logname, filename = self._get_logger_names(cfg)
            logger = Logger(logname, filename)
            logger.warning(f'Running {cfg['name']}')

            # run solver
            Solver(cfg, logger).run(self._args.save)
            
            # clean up
            logger.warning('Program Successfully Executed')
            del(logger)


if __name__ == '__main__':
    main = Main()
    main.run()

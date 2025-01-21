#!.venv/bin/python
import argparse
from src.config import All, InFolder, File, Presets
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
                           default=['input.toml'],
                           help='Runs specified .toml configuration')
        
        # option to save state after run()
        parser.add_argument('-s', '--save', action='store_true',
                            default=False,
                            help='Cache the end state of the mesh')
        
        self._args = parser.parse_args()


    def _get_configs(self):
        if self._args.find_all:
            self._configs = [cfg for cfg in All()]
        
        elif self._args.folder:
            folder = self._args.folder[0]
            self._configs = [cfg for cfg in InFolder(folder)]

        else:
            filename = self._args.config_file[0]
            self._configs = [cfg for cfg in File(filename)]

    def check_settings(self, logger:Logger, cfg:Presets):
        cfg.demo and logger.warning('No configuration file set. Reverting to demo settings')
        (cfg.dt > 0.01) and logger.critical('dt > 0.01 -> Solver irregularities will occur')
        
    def run(self):
        for cfg in self._configs:
            # setup logger
            logger = Logger(cfg.tomlName, cfg.logName)
            logger.warning(f'Running configuration in {cfg.tomlPath}')
            
            self.check_settings(logger, cfg)

            for key,value in cfg:
                logger.info(f'{key} is set to {value}')

            # run solver
            Solver(cfg, logger).run(self._args.save)
            
            # clean up
            logger.warning('Solution Successfully Executed')



if __name__ == '__main__':
    main = Main()
    main.run()

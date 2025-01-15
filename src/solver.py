from .mesh import Meshgrid
from .helperfunctions import deltatime, linspace

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.tri as tri
from matplotlib.animation import PillowWriter


class Solver:
    def __init__(self, cfg:dict, logger=None):
        # get logger
        self._logger = logger
        
        # init methods
        self._set_configuration(cfg)
        self._check_config()
        self._logger and self._logger.info(f'Configuration set for Solver object')
        
        # attributes
        self._mesh = Meshgrid(cfg, self._logger)
        self._logger and self._logger.info(f'Solver successfully instantiated')
    
    def _set_configuration(self, cfg:dict):
        # SETTINGS setup
        self._start_time = cfg.get('settings', {}).get('tStart', 0) #
        self._steps = cfg.get('settings', {}).get('nSteps', 50) #
        self._endtime = cfg.get('settings', {}).get('tEnd', 0) #
        
        self._dt = deltatime(
            self._start_time, self._endtime, self._steps
        )
        self._logger and self._logger.debug(f'delta time computed to {self._dt}')
        
        # GEOMETRY passed to Meshgrid()

        # IO setup
        self._fps = cfg.get('IO', {}).get('writeFrequecy', 0)
        self._save_state = cfg.get('IO', {}).get('save', False)
        
        self._logger and self._logger.info(f'Save state = {self._save_state}')
        
        self._load_file = cfg.get('IO', {}).get('restartFile', False)
        self._cmap = cfg.get('IO', {}).get('cmap', 'viridis')
        
        # custom
        self._fn = cfg.get('name') # get the filepath for TOML
        self._prefix = cfg['name'].split('.')[0]
          
    def _check_config(self):
        if self._dt > 0.02:
            self._logger and self._logger.warning(
                f'DeltaT should be lower than 0.02, '\
                    f'but is {self._dt}. '\
                        'increase step size in TOML.')
            
        if self._start_time and not self._load_file:
            self._logger and self._logger.critical(
                f'Inconsitancy in TOML config {self._fn}. '\
                    'If start time is provided a file to load'\
                        'must be provided.')
            exit()

        if self._start_time > self._endtime:
            self._logger and self._logger.critical(
                'Inconsistant TOML file; Starttime can not be larger than endtime')
            exit()

    def _set_output_folder(self):
        path = Path.cwd() / 'output' / self._prefix
        if not path.exists():
            path.mkdir(parents=True)
        return path

    def _blit(self, ax, x2, y2):
        x, y, cells, amounts = self._mesh.get_plot_data()
        
        # create mesh grid plot
        ax[0].clear()
        tri_collection = tri.Triangulation(x, y, cells)
        self._tpc = ax[0].tripcolor(
            tri_collection, facecolors=amounts,
            cmap=self._cmap, vmin=0, vmax=1)
        ax[0].set_title(f't={self._endtime}, dt={self._dt}')

        ax[0].annotate('Amount within AoI:', (0.1, 0.95))
        ax[0].annotate(f'{self._mesh.total_amount:.3f}',
                       (0.1, 0.9))
        
        # create amount over time plot
        ax[1].clear()
        ax[1].plot(x2, y2)
        ax[1].set_ylim(bottom=0, top=35)
        ax[1].set_xlabel('Deltatime')
        ax[1].set_ylabel('Total amount in AoI')
        ax[1].set_title('Amount in AoI, over time')
    
    def _plot(self):
        self._logger and self._logger.info(f'Producing plot for dt={self._dt}, t={self._endtime}')
        
        # create output folder
        self._fn = self._set_output_folder() / (self._prefix + '.png')
        
        # set start values of both axis in amount over time plot
        x2, y2 = [self._start_time], [self._mesh.total_amount]
        
        # update mesh state
        while self._start_time < self._endtime:
            self._start_time += self._dt
            self._mesh.step(self._dt)
            x2.append(self._start_time)
            y2.append(self._mesh.total_amount)
        
        # draw figure
        self._fig, ax = plt.subplots(1, 2, figsize=(12, 4))
        self._blit(ax, x2, y2)
        
        # add colorbar
        self._fig.colorbar(self._tpc)
        
        # save figure
        plt.savefig(self._fn)
        self._logger and self._logger.info(f'Plot saved to {self._fn}')

    def _animate(self):
        self._logger and self._logger.info(f'writing animation to {self._fn}')
        
        # create the output folder
        self._fn = self._set_output_folder() / (self._prefix + '.gif')
        
        # set values for both axis
        t = linspace(self._start_time, self._endtime, self._steps)
        oil = [0] * len(t)
        
        # create figure and axes
        self._fig, ax = plt.subplots(1, 2, figsize=(12,4))

        # draw figure
        self._blit(ax, t, oil)
        self._fig.colorbar(self._tpc)

        # instantiate writer
        writer = PillowWriter(self._fps)

        # iterate, blit and save video
        with writer.saving(self._fig, self._fn, 100):
            for i, _ in enumerate(t):
                # add amount to oil array
                oil[i] = self._mesh.total_amount

                # draw figure
                self._blit(ax, t, oil)
                
                # grab frame to video
                writer.grab_frame()

                # step the meshgrid once
                self._mesh.step(self._dt)
        
        self._logger and self._logger.info(f'Animation saved to {self._fn}')

    def _save(self):
        self._mesh.save_current_state(self._prefix + '.txt')

    def _load_state(self):
        path = Path().cwd() / 'saved_states' / self._load_file
        if path.exists() and path.is_file():
            self._mesh.load_state(path)
        else:
            raise ImportError(
                f'Filepath {path} seems to be non-existing'
            )
    
    def run(self, save=False):
        # load mesh state from file
        self._load_file and self._load_state()

        # animate or plot
        self._fps and self._animate()
        self._fps or self._plot()
        
        # save state to .txt
        self._save_state | save and self._save()
        

from .mesh import Meshgrid
from .helperfunctions import deltatime, linspace

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.tri as tri
from matplotlib.animation import PillowWriter


class Solver:
    def __init__(self, cfg:dict, logger):
        # get logger
        self._logger = logger
        
        # init methods
        self._set_configuration(cfg)
        self._logger.info(f'Configuration set for Solver object')
        
        # attributes
        self._mesh = Meshgrid(cfg, self._logger)

        self._logger.info(f'Solver successfully instantiated')
    
    def _set_configuration(self, cfg:dict):
        # general setup
        self._save_state = cfg.get('save', False)
        self._logger.info(f'Save state = {self._save_state}')
        
        self._start_time = cfg.get('IO', {}).get('start_time', 0)
        self._endtime = cfg.get('IO', {}).get('end_time', 0)
        self._steps = cfg.get('IO', {}).get('n_steps', 50)
        
        self._dt = deltatime(
            self._start_time, self._endtime, self._steps
        )
        self._logger.debug(f'delta time computed to {self._dt}')
        
        if self._dt > 0.02:
            self._logger.warning(
                f'DeltaT should be lower than 0.02, '\
                    f'but is {self._dt}. '\
                        'increase step size in TOML.')
        
        self._cmap = cfg.get('IO', {}).get('cmap', 'viridis')
        self._fn = cfg.get('name')
        self._prefix = cfg['name'].split('.')[0]
        
        self._fps = cfg.get('animate', {}).get('writeFrequecy', 0)
        
        self._load_file = cfg.get('load_file', False)

        if self._start_time and not self._load_file:
            self._logger.critical(
                f'Inconsitancy in TOML config {self._fn}. '\
                    'If start time is provided a file to load'\
                        'must be provided.'
            )
            exit()

        if self._start_time > self._endtime:
            self._logger.critical('Inconsistant TOML file; Starttime is not larger than endtime')
            # raise ImportError(
            #     f'start_time must be larger than end_time'
            # )
            exit()

    def _set_output_folder(self):
        path = Path.cwd() / 'output' / self._prefix
        if not path.exists():
            path.mkdir(parents=True)
        return path

    def _plot(self):
        self._logger.info(f'Producing plot for dt={self._dt}, t={self._endtime}')
        
        x2, y2 = [self._start_time], [self._mesh.total_amount]
        
        while self._start_time < self._endtime:

            self._start_time += self._dt
            self._mesh.step(self._dt)
            x2.append(self._start_time)
            y2.append(self._mesh.total_amount)

        x, y, cells, amounts = self._mesh.get_plot_data()
        fig, ax = plt.subplots(1, 2, figsize=(12, 4))
        
        tri_collection = tri.Triangulation(x, y, cells)
        tpc = ax[0].tripcolor(
            tri_collection, facecolors=amounts,
            cmap=self._cmap, vmin=0, vmax=1)
        ax[0].set_title(f't={self._endtime}, dt={self._dt}')

        ax[0].annotate('Amount within AoI:', (0.1, 0.95))
        ax[0].annotate(f'{self._mesh.total_amount:.3f}',
                       (0.1, 0.9))
        
        ax[1].plot(x2, y2)
        ax[1].set_title('Amount in AoI, over time')

        fig.colorbar(tpc)
        
        self._fn = self._set_output_folder() / (self._prefix + '.png')
        
        plt.savefig(self._fn)
        self._logger.info(f'Plot saved to {self._fn}')

    def _animate(self):
        self._fn = self._set_output_folder() / (self._prefix + '.gif')
        writer = PillowWriter(self._fps)
        
        fig, ax = plt.subplots(1, 2, figsize=(12,4))
        x, y, cells, amounts = self._mesh.get_plot_data()
        tri_collection = tri.Triangulation(x, y, cells)
        tpc = ax[0].tripcolor(tri_collection, facecolors=amounts,
                        cmap=self._cmap, vmin=0, vmax=1)
        fig.colorbar(tpc, ax=ax[0])

        with writer.saving(fig, self._fn, 100):
            self._logger.info(f'writing animation to {self._fn}')

            t = linspace(self._start_time, self._endtime, self._steps)
            oil = [0] * len(t)

            for i, _ in enumerate(t):
                x, y, cells, amounts = self._mesh.get_plot_data()
                tri_collection = tri.Triangulation(x, y, cells)

                tpc = ax[0].tripcolor(tri_collection, facecolors=amounts,
                                cmap=self._cmap, vmin=0, vmax=1)

                oil[i] = self._mesh.total_amount
                ax[1].clear()
                ax[1].plot(t, oil)

                ax[1].set_ylim(top=34)  # top fit THIS project. Change for other conditions
                
                writer.grab_frame()

                self._mesh.step(self._dt)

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
        self._load_file and self._load_state()

        self._fps and self._animate()
        self._fps or self._plot()
        
        self._save_state | save and self._save()
        

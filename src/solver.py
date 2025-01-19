'''
Module to handle solving of a simulation
'''
from .mesh import Meshgrid
from .helperfunctions import linspace
from .logger import Logger
from .config import Presets

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.tri as tri
from matplotlib.patches import Rectangle
import cv2


class Solver:
    '''
    Class Solver
        params:
            cfg: Presets
            logger: Logger, default None

        methods:
            plot(x2:arrayLike, y2:arrayLike):
                plots the current state of
                the meshgrid, and a lineplot
                from the x2, y2 parameters.
            returns a plt.Figure()

            solve()
                iterates over the timeline given
                in config file, and recalculate
                meshgrid state at each iteration
                creates a plot
    '''
    def __init__(self, cfg:Presets, logger:Logger=None):
        # get logger
        self._logger = logger
        self._cfg = cfg
        self._logger and self._logger.debug(
            f'Logger and Configuration set for Solver object'
            )
        
        # init methods
        
        # attributes
        self._mesh = Meshgrid(self._cfg, self._logger)
        self._logger and self._logger.info(f'Solver successfully instantiated')

    def _set_output_folder(self, pathname:str):
        path = Path.cwd() / pathname / self._cfg.tomlName
        if not path.exists():
            path.mkdir(parents=True)
        self._folder = path
        return path
    
    def _cleanup(self):
        self._set_output_folder('tmp')

        self._logger and self._logger.info(
            f'running removal of {self._folder}'
            )
        
        for f in self._folder.glob('**/*.png'):
            f.unlink()
        parent = self._folder.parent
        self._folder.rmdir()
        parent.rmdir()

    def plot(self, x2, y2):
        fig, ax = plt.subplots(1, 2, figsize=(12, 4))
        x, y, cells, amounts = self._mesh.get_plot_data()
        
        # create mesh grid plot
        ax[0].clear()
        tri_collection = tri.Triangulation(x, y, cells)
        tpc = ax[0].tripcolor(
            tri_collection, facecolors=amounts,
            cmap=self._cfg.cmap, vmin=0, vmax=1)
        ax[0].set_title(f't={self._cfg.tEnd}, dt={self._cfg.dt}')

        ax[0].annotate('Amount within AoI:', (0.1, 0.95))
        ax[0].annotate(f'{self._mesh.total_amount:.3f}',
                       (0.1, 0.9))
        
        (x_min, x_max), (y_min, y_max) = self._cfg.borders
        
        rect = Rectangle((x_min, y_min),
                         width=(x_max - x_min),
                         height=(y_max - y_min),
                         facecolor='none',
                         linewidth=2,
                         edgecolor='r'
                         )
        
        ax[0].add_patch(rect)
        
        # create amount over time plot
        ax[1].clear()
        ax[1].plot(x2, y2)
        ax[1].set_ylim(bottom=0, top=100)
        ax[1].set_xlabel('Deltatime')
        ax[1].set_ylabel('Total amount in AoI')
        ax[1].set_title('Amount in AoI, over time')
        
        fig.suptitle(f'Solution for {self._cfg.tomlPath}')
        fig.colorbar(tpc, ax=ax[0])
        return fig
    
    def solve(self):
        x2 = linspace(self._cfg.tStart, self._cfg.tEnd, self._cfg.nSteps)
        y2 = []
        
        for _ in x2:
            y2.append(self._mesh.total_amount)
            self._mesh.step(self._cfg.dt)
        
        self._logger and self._logger.info(
            f'Amount within {self._cfg.borders} at t={self._cfg.tEnd} is {self._mesh.total_amount}'
        )

        # create output paths
        self._set_output_folder('output')
        fn = self._folder / f'{self._cfg.tomlName}.png'

        fig = self.plot(x2, y2)
        fig.savefig(fn)

    def animate(self):
        # set video file name
        video_path = self._set_output_folder('output') / f'{self._cfg.tomlName}.mp4'
        
        # create videoWriter and define Codec
        width, height, layers = 1200, 400, 3
        fourcc = cv2.VideoWriter_fourcc(*'avc1')
        video = cv2.VideoWriter(video_path, fourcc, self._cfg.wF, (width, height))

        # set temp output folder
        self._set_output_folder('tmp')


        x2 = linspace(self._cfg.tStart, self._cfg.tEnd, self._cfg.nSteps)
        y2 = [0] * len(x2)

        
        for i, _ in enumerate(x2):
            fn = self._folder / f'{self._cfg.tomlName}_{i}.png'
            
            y2[i] = self._mesh.total_amount
            
            fig = self.plot(x2, y2)
            fig.savefig(fn)
            plt.close()

            video.write(cv2.imread(fn))

            self._mesh.step(self._cfg.dt)
        
        self._logger and self._logger.info(
            f'Amount within {self._cfg.borders} at t={self._cfg.tEnd} is {self._mesh.total_amount}'
        )
        cv2.destroyAllWindows()
        video.release()

        self._cleanup()

    def save_mesh(self):
        self._mesh.save_current_state(self._cfg.tomlName + '.txt')

    def load_state(self):
        path = Path().cwd() / 'saved_states' / self._cfg.restartFile
        if path.exists() and path.is_file():
            self._mesh.load_state(path)
        else:
            raise ImportError(
                f'Filepath {path} seems to be non-existing'
            )
    
    def run(self, save=False):
        # load mesh state from file
        self._cfg.restartFile and self.load_state()

        # animate or plot
        self._cfg.wF and self.animate()
        self._cfg.wF or self.solve()
        
        # save state to .txt
        self._cfg.save | save and self.save_mesh()
        

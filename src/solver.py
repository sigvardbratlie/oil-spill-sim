from .mesh import Meshgrid

import matplotlib.pyplot as plt
import matplotlib.tri as tri
from matplotlib.animation import PillowWriter

from .helperfunctions import deltatime, linspace

class Solver:
    def __init__(self, cfg:dict):
        # attributes
        self._mesh = Meshgrid(cfg)
        
        # init methods
        self.set_configuration(cfg)
        
        # run solver upon instatiation
        # self.run()
    
    def set_configuration(self, cfg:dict):
        # general setup
        self._save_state = cfg.get('save', False)
        self._start_time = cfg.get('IO', {}).get('start_time', 0)
        self._steps = cfg.get('IO', {}).get('n_steps', 50)
        self._endtime = cfg.get('IO', {}).get('end_time', 0.5)
        self._dt = deltatime(
            self._start_time, self._endtime, self._steps
        )
        
        self._cmap = cfg.get('IO', {}).get('cmap', 'viridis')
        self._fn = cfg.get('name')
        
        self._fps = cfg.get('animate', {}).get('writeFrequecy', 0)
        
        self.load_file = cfg.get('load_file')

        try:
   
            if self._start_time:
                self.load_file


        except KeyError:
            raise ImportError(
                f'Inconsistent config file {self._fn}. if start time is provided \
                    a path for a file to load must also be provided'
            )

        self._prefix = cfg['name'].split('.')[0]


    def plot(self):
        print('producing plot ...')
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
        plt.show()

    def animate(self):
        writer = PillowWriter(self._fps)
        fig, ax = plt.subplots(1, 2, figsize=(12,4))

        with writer.saving(fig, self._prefix + '.gif', 100):
            print('writing to', self._prefix, '...')

            t = linspace(self._start_time, self._endtime, self._steps)
            oil = [0 for _ in t]

            for i, _ in enumerate(t):
                x, y, cells, amounts = self._mesh.get_plot_data()
                tri_collection = tri.Triangulation(x, y, cells)
                ax[0].tripcolor(tri_collection, facecolors=amounts,
                                cmap=self._cmap, vmin=0, vmax=1)

                oil[i] = self._mesh.total_amount
                ax[1].clear()
                ax[1].plot(t, oil)
                
                writer.grab_frame()

                self._mesh.step(self._dt)

    def save(self):
        self._mesh.save_current_state(self._prefix + '.txt')

    def load_state(self):
        raise ModuleNotFoundError(
            'Load method not implemented'
        )
    
    def run(self, save=False):
        self._fps and self.animate()
        self._fps or self.plot()
        
        self._save_state | save and self.save()
        

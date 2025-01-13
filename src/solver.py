from .mesh import Meshgrid

import matplotlib.pyplot as plt
import matplotlib.tri as tri
from matplotlib.animation import PillowWriter

from .helperfunctions import deltatime, linspace

class Solver:
    def __init__(self, cfg):
        self._mesh = Meshgrid(cfg)

        try:
            # general plot setup
            self._save_state = cfg['save']
            self._start_time = cfg['IO']['start_time']
            self._steps = cfg['IO']['n_steps']
            self._endtime = cfg['IO']['end_time']
            self._dt = deltatime(
                self._start_time, self._endtime, self._steps
            )
            
            self._cmap = cfg['IO']['cmap']
            self._fn = cfg['name']

            # animation setup
            if self._start_time:
                self.load_file = cfg['load_file']
                self.load_state()

            self._fps = cfg['animate']['writeFrequecy']
            # self._length = cfg['animate']['length']

            self._outpath = cfg['name']

        except KeyError:
            raise ImportError(
                'Inconsistent config file ... '
            )

        # run solver upon instatiation
        # self.run()

    def plot(self):
        x2, y2 = [self._start_time], [self._mesh.total_amount]
        while self._start_time < self._endtime:

            self._start_time += self._dt
            self._mesh.step(self._dt)
            x2.append(self._start_time)
            y2.append(self._mesh.total_amount)

        print('not implemented display of oil amount in the plot')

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

        with writer.saving(fig, self._outpath + '.gif', 100):
            print('writing to', self._outpath, '...')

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

    def run(self, save=False):
        self._fps and self.animate()
        self._fps or self.plot()
        
        self._save_state | save and self.save()
        

    def save(self):
        self._mesh.save_current_state(self._fn + '.txt')

    def load_state(self):
        raise ModuleNotFoundError(
            'Load method not implemented'
        )

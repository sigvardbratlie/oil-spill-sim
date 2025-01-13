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
        while self._start_time < self._endtime:
            self._start_time += self._dt
            self._mesh.step(self._dt)

        print('not implemented display of oil amount in the plot')

        x, y, cells, amounts = self._mesh.get_plot_data()
        fig, ax = plt.subplots(1, 2, figsize=(12, 4))
        tri_collection = tri.Triangulation(x, y, cells)
        tpc = ax[0].tripcolor(
            tri_collection, facecolors=amounts, cmap=self._cmap)
        fig.colorbar(tpc)

        plt.title(f', t={self._endtime}, dt={self._dt}')
        
        plt.show()

    def animate(self):
        writer = PillowWriter(self._fps)
        fig, ax = plt.subplots()

        with writer.saving(fig, self._outpath + '.gif', 100):
            print('writing to', self._outpath, '...')
            for _ in linspace(self._start_time, self._endtime, self._steps):
                x, y, cells, amounts = self._mesh.get_plot_data()

                tri_collection = tri.Triangulation(x, y, cells)
                ax.tripcolor(tri_collection, facecolors=amounts, cmap='plasma')
                self._mesh.calc_total_amount()
                ax.set_title(
                    f'Spill in AOI {round(self._mesh._total_amount, 3)}'
                )
                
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

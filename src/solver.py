from .mesh import Meshgrid

import matplotlib.pyplot as plt
from matplotlib.animation import PillowWriter
import matplotlib.tri as tri


class Solver:
    def __init__(self, cfg):
        self._mesh = Meshgrid(cfg)

        try:
            # general plot setup
            self._dt = cfg['IO']['deltatime']
            self._endtime = cfg['IO']['end_time']
            self._cmap = cfg['IO']['cmap']

            # animation setup
            self._start_time = cfg['animate']['start_time']
            if self._start_time:
                self.load_file = cfg['load_file']
                self.load_state()

            self._fps = cfg['animate']['writeFrequecy']
            self._length = cfg['animate']['length']

            self._outpath = cfg['name'] + '.gif'

        except KeyError:
            raise ImportError(
                'Inconsistent config file ... '
            )

        # run solver upon instatiation
        self.run()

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

        with writer.saving(fig, self._outpath, 100):
            for i in range(int(self._fps * self._length)):
                x, y, cells, amounts = self._mesh.get_plot_data()

                tri_collection = tri.Triangulation(x, y, cells)
                ax.tripcolor(tri_collection, facecolors=amounts, cmap='plasma')
                ax.set_title(
                    f'time:{round(i//self._fps):<10}\
                        dt={self._dt}\
                          t={round(i*self._dt, 1):<10}'
                          )
                writer.grab_frame()

                self._mesh.step(self._dt)

    def run(self):
        self._fps and self.animate()
        self._fps or self.plot()

    def save(self):
        pass

    def load_state(self):
        raise ModuleNotFoundError(
            'Load method not implemented'
        )

from .mesh import Meshgrid
from settings.settings import * # replace with TOML config

import matplotlib.pyplot as plt
from matplotlib.animation import PillowWriter
import matplotlib.tri as tri

class Solver:
    def __init__(self, filepath):
        self._mesh = Meshgrid(filepath)
    
    def plot(self):
        x, y, cells, amounts = self._mesh.get_plot_data()
        fig, ax = plt.subplots()
        tri_collection = tri.Triangulation(x, y, cells)
        tpc = ax.tripcolor(tri_collection, facecolors=amounts, cmap='plasma')
        fig.colorbar(tpc)
        plt.show()

    def animate(self, FPS:int, seconds:float, outpath='test.gif', deltatime:float=0.01):
        writer = PillowWriter(FPS)
        fig, ax = plt.subplots()

        with writer.saving(fig, outpath, 100):
            for i in range(FPS * seconds):
                x, y, cells, amounts = self._mesh.get_plot_data()

                tri_collection = tri.Triangulation(x, y, cells)
                ax.tripcolor(tri_collection, facecolors=amounts, cmap='plasma', label=f'')
                ax.set_title(f'time:{round(i//FPS):<10} dt={deltatime} t={round(i*deltatime,1):<10}')
                writer.grab_frame()

                self._mesh.step(deltatime)

    def save(self):
        pass

    def load(self):
        pass
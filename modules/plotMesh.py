import matplotlib.patches as patches
import numpy as np
import matplotlib.pyplot as plt
from modules.mesh import *
from modules.meshObjects import *

class PlotMesh:
    def __init__(self,mesh:Meshgrid):
        self._mesh = mesh
        self._startpoint = mesh._startpoint
        self._fishing_zone = mesh._fishing_zone
        self._points = mesh._points
        self._x = [p._x for p in mesh._points]
        self._y = [p._y for p in mesh._points]
        self.tri_id = []
        self.oil = []
        for cell in mesh._cells.values():
            if isinstance(cell, TriangleCell):
                triangle = [self.points.index(p) for p in cell._points]
                self.tri_id.append(triangle)
                self.oil.append(cell.oil)
        self.startpoint = 0
        self.flowfunction = mesh.flowfunction

    @property
    def mesh(self):
        return self._mesh
    @property
    def startpoint(self):
        return self._startpoint
    @startpoint.setter
    def startpoint(self, value):
        self._startpoint = value
    @property
    def fishing_zone(self):
        return self._fishing_zone
    @property
    def points(self):
        return self._points
    @property
    def x(self):
        return self._x
    @property
    def y(self):
        return self._y

    def plot_mesh(self,view_oil=False):
        plt.figure(figsize=(10, 10))
        if view_oil:
            plt.tripcolor(self.x, self.y, self.tri_id, facecolors=self.oil, cmap='plasma')
        plt.triplot(self.x, self.y, self.tri_id, 'g-', alpha=0.6)
        plt.colorbar()
        plt.axis('equal')
        plt.show()
    def plot_flow(self):
        X = np.linspace(min(self.x), max(self.x), 20)
        Y = np.linspace(min(self.y), max(self.y), 20)
        X, Y = np.meshgrid(X, Y)
        U,V = self.flowfunction(X,Y)
        plt.figure(figsize=(10, 10))
        plt.quiver(X, Y, U, V, scale=15, color='red')
        plt.axis('equal')
        plt.show()
    def plot_all(self):
        X = np.linspace(min(self.x), max(self.x), 20)
        Y = np.linspace(min(self.y), max(self.y), 20)
        X, Y = np.meshgrid(X, Y)
        U, V = self.flowfunction(X, Y)

        rect = patches.Rectangle(self.fishing_zone['anchor_point'], self.fishing_zone['width'],
                                 self.fishing_zone['height'], edgecolor='blue', facecolor='red', alpha=0.4)

        plt.figure(figsize=(10, 10))

        plt.tripcolor(self.x, self.y, self.tri_id, facecolors=self.oil, cmap='plasma')
        plt.quiver(X, Y, U, V, scale=15, color='red')
        plt.triplot(self.x, self.y, self.tri_id, 'g-', alpha=0.6)
        ax = plt.gca()
        ax.add_patch(rect)
        plt.colorbar()
        plt.axis('equal')
        plt.show()



if __name__ == '__main__':
    mesh = Meshgrid('bay.msh')
    plot = PlotMesh(mesh)



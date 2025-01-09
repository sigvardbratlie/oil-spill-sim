import matplotlib.pyplot as plt
import matplotlib.tri as tri


def plot_mesh(x, y, cells, amounts):
    cmap = plt.cm.viridis
    colors = cmap(amounts)

    fig, ax = plt.subplots()
    tri_collection = tri.Triangulation(x, y, cells)
    tpc = ax.tripcolor(tri_collection, facecolors=amounts)
    fig.colorbar(tpc)
    plt.tight_layout()
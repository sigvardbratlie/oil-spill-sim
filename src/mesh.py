'''
Module with classes needed to represent a mesh grid.
Code is reused from submission of assignment 5, inf201, fall 2024
'''
import meshio
from .meshObjects import Point, CellFactory
from .plotter import plot_mesh
  
# Container class to represent Mesh grid
class Meshgrid:
    '''
    Container class to represent Mesh grid
    Params:
        msh: object returned by meshio.read(.msh-file)
    '''
    def __init__(self, filepath):
        # general setup
        self._msh = meshio.read(filepath)
        self._CF = CellFactory()

        # container
        self._cells = {}

        # init methods
        self._create_cells() # Populate the container with cells
        #self._find_neighbours() # Popluate the cells with neighbours

        self._index = 0 # for iteration purposes
    
    def __call__(self, index:int):
        return self._cells[index]
    
    def __iter__(self):
        return iter(self._cells.values())

    def _create_cells(self):
        # setup Points in a dict for easy access
        points_dict = {i: Point(i, x, y) 
                       for i,(x, y, _) in enumerate(self._msh.points)}
        
        # set counter
        cell_index = 0

        # iterate through msh data file
        for i, kind in enumerate(self._msh.cells): # two kinds: 'line' and 'triangle'
            if kind.type in ['line', 'triangle']:
                for point_keys in self._msh.cells[i].data: # list of Point indices

                    points = [points_dict[key] for key in point_keys] # map cell Points to a list
                    cell = self._CF(kind.type, cell_index, points) # create the Cell child object
                    self._cells[cell_index] =  cell # map cell to Mesh
                    cell_index += 1 # increase counter
        

    def _find_neighbours(self):  
        # find neighbours
        for cell_index in self._cells.keys(): # iterate through all cells
            cell = self._cells[cell_index]
            
            for key in self._cells.keys(): # iterate through all the cells again
                if key != cell_index: # skip the current cell with cell_index
                    cell.store_neighbour(self._cells[key]) # run neighbour check for all cells


    def get_plot_data(self) -> tuple:
        points = self._msh.points
        x, y = points[:,0], points[:,1]
        
        cells, amount = [], []
        for cell in self._cells.values():
            if cell.area: # only triangle cells have area
                cells.append([int(point.index) for point in cell])
                amount.append(cell.amount)
        
        return x, y, cells, amount
        

    def plot(self):
        x, y, c, a = self.get_plot_data()
        return plot_mesh(x, y, c, a)
    
    def run(self, deltatime:float):
        for cell in self:
            cell.area and cell.update_amount(deltatime) # only TriCells

    def save_current_state(self, filename):
        with open(filename, 'w') as file:
            #file.write(self.curent_timestep, self.delta_t)
            file.write('HEADER\n')
            for cell in self._cells.values():
                file.write(str(cell) + '\n')


    def load_state(self, filename):
        with open(filename, 'r') as file:
            HEADER = file.readline()
            cells = [line.strip().split() for line in file.readlines()]

            for i, kind, amount in cells:
                self._cells[int(i)].set_amount(float(amount))


    # def list_neighbours(self, keys=None):
    #     '''
    #     Method to list cells and their neighbour cells
    #     Pass the key argument to print a specific cell
    #     with index = key.
    #     '''
    #     print(f"{'Cell':>5}\t{'Type'}\t\t{'Neighbours'}")
    #     if not keys:
    #         keys = self._cells
    #     for key in keys:
    #         print(f"{key:>5}\t{self._cells[key].type}\t{self._cells[key].neighbours}")
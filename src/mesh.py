'''
Module with classes needed to represent a mesh grid.
Code is reused from submission of assignment 5, inf201, fall 2024
'''
import meshio
from .meshObjects import Point, CellFactory
from pathlib import Path
import numpy as np


# Container class to represent Mesh grid
class Meshgrid:
    '''
    Container class to represent Mesh grid
    Params:
        msh: object returned by meshio.read(.msh-file)
    '''
    def __init__(self, cfg):
        # general setup
        self._msh = meshio.read(cfg['mesh'])
        self._CF = CellFactory()

        # container
        self._cells = {}
        self._init_loc = cfg['geometry']['start_point']

        # area of interest i.e. fishing grounds
        self._aoi = cfg['geometry']['area_of_interest']
        self._aoi_cells = []
        self._total_amount = 0
        
        # init methods
        self._create_cells()  # Populate the container with cells
        self._find_neighbours()  # Popluate the cells with neighbours
        self.calc_total_amount()  # update the total amount

        self._index = 0  # for iteration purposes
    
    @property
    def total_amount(self):
        return self._total_amount
    
    def __call__(self, index: int):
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
                    cell.calculate_initial_amount(self._init_loc)
                    
                    # append cells within the fishing grounds
                    x1, y1 = cell.centerpoint
                    (_,x2), (_,y2) = self._aoi
                    if (x1 <= x2) and (y1 <= y2):
                        self._aoi_cells.append(cell)
        
                    self._cells[cell_index] = cell # map cell to Mesh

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

    def save_current_state(self, filename):
        path = Path.cwd() / 'saved_states'
        if not path.exists():
            path.mkdir(parents=True)
        file_path = path / filename
        with open(file_path, 'w') as file:
            #file.write(self.curent_timestep, self.delta_t)
            file.write('INCLUDE SETTINGS OR CONFIGURATION?\n')
            for cell in self._cells.values():
                file.write(str(cell) + '\n')

    def load_state(self, filename):
        with open(filename, 'r') as file:
            HEADER = file.readline()
            cells = [line.strip().split() for line in file.readlines()]

            for i, kind, amount in cells:
                self._cells[int(i)].set_amount(float(amount))

    def calc_total_amount(self):
        self._total_amount = sum([cell.amount for cell in self._aoi_cells])
    
    def step(self, deltatime:float):
        for cell in self:
            cell.area and cell.update_amount(deltatime) # only update TriCells
        self.calc_total_amount()

    # """
    # ARE THESE FUNCTIONS TEMPORARY OR PERMANENT?
    # """

    # def check_if_above_zero(self,deltatime):
    #     for cell in self:
    #         if cell.area:
    #             if not cell.check_above_zero_cell(deltatime):
    #                 return False
    #     return True
    
    # def calculate_max_dt(self,from_=0,to_=0.006,step=1000):
    #     '''
    #     calculate the critical value for deltatime. Define a desired range and step
    #     '''
    #     dt_val = np.linspace(from_,to_,step)
    #     for dt in dt_val:
    #         if not self.check_if_above_zero(dt):
    #             return dt
    #     return to_

'''
Module with classes needed to represent a mesh grid.
Code is reused from submission of assignment 5, inf201, fall 2024
'''
import meshio
from .meshObjects import Point, CellFactory,TriangleCell
from config.settings import fishing_zone
from typing import Optional

  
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
        self._init_loc = cfg['geometry']['spill_location']

        # fishinggrounds
        self._fish_area = cfg['geometry']['fishing_grounds']
        self._fish_cells = []
        self._total_amount = 0
        
        # init methods
        self._create_cells() # Populate the container with cells
        self._find_neighbours() # Popluate the cells with neighbours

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
                    cell.calculate_initial_amount(self._init_loc)
                    
                    # append cells within the fishing grounds
                    x1, y1 = cell.centerpoint
                    (_,x2), (_,y2) = self._fish_area
                    if (x1 <= x2) and (y1 <= y2):
                        self._fish_cells.append(cell)
        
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

    def step(self, deltatime:float):
        for cell in self:
            cell.area and cell.update_amount(deltatime) # only update TriCells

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

    def calc_total_amount(self):
        return sum([cell.amount for cell in self._fish_cells])
    
    # def cells_fishing_zone(self,fishing_zone:dict[str:any]) -> list[TriangleCell]:
    #     '''
    #     :param fishing_zone: dictionary from settings file.
    #     :return returns a list of cells that are within the fishing zone
    #     '''
    #     x_u = fishing_zone['width']
    #     y_u = fishing_zone['height']
    #     x_l = fishing_zone['anchor_point'][0]
    #     y_l = fishing_zone['anchor_point'][1]
    #     cells = []
    #     for cell in self:
    #         if isinstance(cell,TriangleCell):
    #             for point in cell:
    #                 if x_l<point.x<x_u and y_l<point.y<y_u and cell not in cells:
    #                     cells.append(cell)
    #     return cells
    
    # def get_total_amount(self,cells: Optional[list[TriangleCell]] = None) -> float:
    #     '''
    #     The function calculates the total amount for the mesh by default.
    #     :param cells: optional input for calculation total amount for list of TriangleCells
    #     :return total amount
    #     '''
    #     total_amount = 0
    #     if cells:
    #         for cell in cells:
    #             total_amount += cell.amount
    #     else:
    #         for cell in self:
    #             total_amount += cell.amount
    #     return total_amount
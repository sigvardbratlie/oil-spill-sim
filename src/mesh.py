'''
Module with classes needed to represent a mesh grid.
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
    def __init__(self, cfg, logger=None):
        self._logger = logger
        self._CF = CellFactory()

        # container
        self._cells = {}
        self._total_amount = 0

        # general setup
        self._read_file(cfg) # read in mesh
        self._set_geometry(cfg)
        
        # init methods
        self._create_cells()  # Populate the container with cells
        self._logger and self._logger.info(f'{len(self._cells.values())} cells created')
        
        self._find_neighbours()  # Popluate the cells with neighbours
        
        self.calc_total_amount()  # update the total amount
    
    @property
    def total_amount(self):
        return self._total_amount
    
    def __call__(self, index: int):
        return self._cells[index]
    
    def __iter__(self):
        return iter(self._cells.values())

    def _read_file(self, cfg:dict):
        '''
        reads in the mesh specified in the config file
        :param cfg: the config file dictionary
        '''
        rf = cfg.get('settings', {}).get('meshName', 'bay.msh')
        self._msh = meshio.read(rf)
        self._logger and self._logger.debug(f'mesh read from {rf}')

    def _set_geometry(self, cfg:dict):
        '''
        assigns attributes from the config file
        :param cfg: the config file dictionary
        '''
        # area of interest i.e. fishing grounds
        self._init_loc = cfg.get('geometry', {}).get('start_point', [0.35, 0.45])
        self._aoi = cfg.get('geometry', {}).get('borders', [[0.0, 0.45], [0.0, 0.2]])
        self._logger and self._logger.debug(f'start point read in as {self._init_loc}')
        self._logger and self._logger.debug(f'area of interest read in as {self._aoi}')
        self._aoi_cells = []
        
    def _create_cells(self):
        '''
        creates all Triangle and Line cells with the cell factory and calculates the initial amount
        '''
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
        '''finds all neighbours for all cells and stores them in the cell object'''
        for cell_index in self._cells.keys(): # iterate through all cells
            cell = self._cells[cell_index]
            
            for key in self._cells.keys(): # iterate through all the cells again
                if key != cell_index: # skip the current cell with cell_index
                    cell.store_neighbour(self._cells[key]) # run neighbour check for all cells

    def get_plot_data(self) -> tuple[np.ndarray,np.ndarray,list,list]:
        '''
        calculates the necessary data for plotting
        :return: a tuple with all x-values, v-values,cells and the amounts
        '''
        points = self._msh.points
        x, y = points[:,0], points[:,1]
        
        cells, amount = [], []
        for cell in self._cells.values():
            if cell.area: # only triangle cells have area
                cells.append([int(point.index) for point in cell])
                amount.append(cell.amount)
        
        return x, y, cells, amount   

    def save_current_state(self, filename:str):
        '''
        saves the current state to the "saved_states" folder. If the folder does not exist, the program wil create it.
        :param filename: the name of the file with suffix
        '''
        path = Path.cwd() / 'saved_states'
        if not path.exists():
            path.mkdir(parents=True)
        file_path = path / filename
        with open(file_path, 'w') as file:
            #file.write(self.curent_timestep, self.delta_t)
            file.write('INCLUDE SETTINGS OR CONFIGURATION?\n')
            for cell in self._cells.values():
                file.write(str(cell) + '\n')

    def load_state(self, filepath:str):
        '''
        loads and reads in the saved_state file and updates the amounts of each cell
        :param filename: the name of the filepath with suffix
        '''
        with open(filepath, 'r') as file:
            HEADER = file.readline()
            cells = [line.strip().split() for line in file.readlines()]
            for i, _, amount in cells:
                self._cells[int(i)].amount = float(amount)

    def calc_total_amount(self):
        '''calculates the total amount of oil in the area of interest'''
        self._total_amount = sum([cell.amount for cell in self._aoi_cells])
    
    def step(self, deltatime:float):
        '''
        updates all the amounts in each cell according to the deltatime
        :param deltatime: the size of each step in the simulation
        '''
        for cell in self:
            cell.area and cell.update_amount(deltatime) # only update TriCells
        self.calc_total_amount()


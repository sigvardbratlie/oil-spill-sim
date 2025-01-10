'''
Module with classes needed to represent a mesh grid.
Code is reused from submission of assignment 5, inf201, fall 2024
'''
from abc import ABC, abstractmethod

# points class
class Point:
    '''
    Base class to represent a point on a plane.
    Params:
        index: int,
        x: float
        y: float
    '''
    def __init__(self, index:int, x:float, y:float):
        self._index = index
        self._x = x
        self._y = y
    
    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y
    
    def __str__(self):
        return f'P{self._index}'
    
    def __repr__(self):
        return self.__str__()
    

# base class
class Cell(ABC):
    '''
    Parent class for different type of Cell objects
    Abstract method to append correct neighbours:
        self.store_neighbours()
    '''
    def __init__(self, index, points):
        self._index = index
        self._points = points
        self._neighbours = []

        self._midpoint = []

        self.type = self.__class__.__name__
    
    @property
    def neighbours(self):
        return self._neighbours
    
    @property
    def points(self):
        return self._points
    
    @property
    def index(self):
        return self._index
    
    @property
    def midpoint(self):
        return self._midpoint

    @abstractmethod
    def store_neighbour(self, cell):
        pass
    
    @abstractmethod
    def calculate_midpoint(self):
        pass

    def __str__(self):
        return f'{self._index}Cell'
    
    def __repr__(self):
        return self.__str__()
    

# child classes
class TriangleCell(Cell):
    '''
    Class to represent TriangleCell in a Mesh grid
    Params:
        index: int
        points: list[Point], len = 3.
    '''
    def __init__(self, index, points):
        super().__init__(index, points)
    
    def __str__(self):
        return f'#{self._index} TriCell'
    
    def store_neighbour(self, cell):
        i = 0 # set counter
        for point in cell._points: # iterate thoug points of neighbour candidate
            if point in self._points:
                i += 1
        if i > 1: # a neighbour is found
            self._neighbours.append(cell)
    
    def calculate_midpoint(self):
        x, y = 0, 0
        for point in self.points:
            x += point.x
            y += point.y
        self._midpoint = x/3, y/3    


class LineCell(Cell):
    '''
    Class to represent LineCell in a Mesh grid
    Params:
        index: int
        points: list[Point], len = 2.
    '''
    def __init__(self, index:int, points:list):
        super().__init__(index, points)

    def __str__(self):
        return f'#{self._index} LinCell'

    def store_neighbour(self, cell):
        i = 0 # set counter
        for point in cell._points: # iterate throug points in possible neighbour
            if point in self._points:
                i += 1
        if i == 0: # not a neighbour
            return
        elif i == 1 and type(cell) != LineCell: # not a neighbour
            return
        self._neighbours.append(cell)


    def calculate_midpoint(self):
        x, y = 0, 0
        for point in self.points:
            x += point.x
            y += point.y
        self._midpoint = x/2, y/2


# factory class
class CellFactory:
    '''
    Factory class to create Cell children on the fly
    Call self with params:
        kind: str 'triangle'|'line'
        index: int
        points: List[Points] len = 2 for 'line' or 3 for 'triangle'
    '''
    def __init__(self):
        self._kind = {
            'triangle': TriangleCell,
            'line': LineCell
        }
    def create(self, kind:str, index, points) -> TriangleCell|LineCell:
        return self._kind[kind](index, points)
    
    def __call__(self, *args, **kwds) -> TriangleCell|LineCell:
        return self.create(*args, **kwds)

  
# Container class to represent Mesh grid
class Mesh:
    '''
    Container class to represent Mesh grid
    Params:
        msh: object returned by meshio.read(.msh-file)
    '''
    def __init__(self, msh):
        # general setup
        self._msh = msh
        self._CF = CellFactory()

        # container
        self._cells = {}
        self._create_cells() # Populate the container with cells
        self._find_neighbours() # Popluate the cells with neighbours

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


    def list_neighbours(self, keys=None):
        '''
        Method to list cells and their neighbour cells
        Pass the key argument to print a specific cell
        with index = key.
        '''
        print(f"{'Cell':>5}{'\t'}{'Type'}{'\t\t'}{'Neighbours'}")
        if not keys:
            keys = self._cells
        for key in keys:
            print(f"{key:>5}{'\t'}{self._cells[key].type}{'\t'}{self._cells[key].neighbours}")
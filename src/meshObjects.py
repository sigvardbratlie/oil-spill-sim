from abc import ABC, abstractmethod
import src.helperfunctions as H


# points class
class Point:
    '''
    Base class to represent a point on a plane.
    Params:
        index: int,
        x: float
        y: float
    '''
    def __init__(self, index: int, x: float, y: float):
        self._index = index
        self._x = x
        self._y = y
        self.coordinate = x, y

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    @property
    def index(self):
        return self._index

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

        self._area = None
        self._centerpoint = None

        self._amount = 0  # this is the container to be updated through time.
        self._velocity = 0, 0

        self.type = self.__class__.__name__

    @property
    def neighbours(self):
        return self._neighbours

    @property
    def neighbors(self):
        return self._neighbours

    @property
    def points(self):
        return self._points

    @property
    def index(self):
        return self._index

    @property
    def centerpoint(self):
        return self._centerpoint

    @property
    def amount(self):
        return self._amount

    @property
    def area(self):
        return self._area

    @property
    def velocity(self):
        return self._velocity

    @abstractmethod
    def store_neighbour(self, cell):
        pass

    @abstractmethod
    def calculate_centerpoint(self):
        pass

    @abstractmethod
    def update_amount(self):
        pass

    def set_amount(self, value: float | int) -> None:
        self._amount = value

    def __str__(self):
        return f'{self._index}Cell'

    def __repr__(self):
        return self.__str__()

    def __iter__(self):
        return iter(self._points)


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

        # init methods
        self.calculate_centerpoint()
        self.calculate_velocity()
        self.calculate_area()

    @property
    def area(self):
        return self._area

    def __str__(self):
        return f'{self._index} TriCell {self.amount}'

    def store_neighbour(self, ncell):
        shared_points = []
        for point in ncell._points:  # iterate thoug points of ngh candidate
            if point in self._points:
                shared_points.append(point.coordinate)

        if len(shared_points) > 1:  # a neighbour is found
            # calc scaled normal vector

            scaled_normal = H.calc_scaled_normal_vector(
                shared_points, self.centerpoint)
            self._neighbours.append((ncell, scaled_normal))

    def calculate_centerpoint(self) -> tuple[float, float]:
        x, y = 0, 0
        for point in self.points:
            x += point.x
            y += point.y
        self._centerpoint = x/3, y/3
        return self._centerpoint

    def get_coordinates(self) -> list[tuple[float, float]]:
        coordinates = []
        for point in self.points:
            coordinates.append((point.x, point.y))
        return coordinates

    def calculate_area(self) -> float:
        coordinates = self.get_coordinates()
        self._area = H.calc_triangle_area(coordinates)
        return self._area

    def calculate_velocity(self) -> tuple[float, float]:
        x, y = self._centerpoint
        self._velocity = H.flowfunction(x, y)
        return self._velocity

    def calculate_initial_amount(self, init_loc: tuple | list) -> float:
        x, y = self._centerpoint
        amount = H.init_amount(x, y, init_loc)
        self._amount = amount

    def update_amount(self, deltatime) -> None:
        up = 0
        for neighbor, scaled_normal in self.neighbors:
            v1 = self.velocity
            v2 = neighbor.velocity
            flux = H.flux_function(
                self.amount, neighbor.amount, v1, v2, scaled_normal
            )

            up = up - deltatime/self.area * flux

        self._amount += up

        # handle floating point inaccuracies
        if self._amount < 0:
            print(f'Cell {self} is calculated to less than 0')
            self._amount = 0

    # def check_above_zero_cell(self, deltatime) -> bool:
    #     '''
    #     function to calculte the critical value for deltatime.
    #     '''
    #     up = 0
    #     for neighbor, scaled_normal in self.neighbors:
    #         v1 = self.velocity
    #         v2 = neighbor.velocity
    #         flux = H.flux_function(
    #             self.amount, neighbor.amount, v1, v2, scaled_normal
    #         )
    #         up = up - deltatime/self.area * flux
    #         if (self._amount + up) >= 0:
    #             return True
    #         else:
    #             return False
            
    # def calculate_flux(self):
    #     for neighbor, scaled_normal in self.neighbors:
    #         v1 = self.velocity
    #         v2 = neighbor.velocity
    #         flux = H.flux_function(
    #             self.amount, neighbor.amount, v1, v2, scaled_normal)
    #     return flux


class LineCell(Cell):
    '''
    Class to represent LineCell in a Mesh grid
    Params:
        index: int
        points: list[Point], len = 2.
    '''
    def __init__(self, index: int, points: list):
        super().__init__(index, points)

        self.calculate_centerpoint()

    def __str__(self):
        return f'{self._index} LinCell {self.amount}'

    def store_neighbour(self, cell):
        '''Kept for extendability reasons'''
        # i = 0  # set counter
        # for point in cell._points:  # iterate throug points in possible ngh
        #     if point in self._points:
        #         i += 1
        # if i == 0:  # not a neighbour
        #     return
        # elif i == 1 and type(cell) != LineCell:  # not a neighbour
        #     return
        # self._neighbours.append(cell)
        pass

    def calculate_centerpoint(self):
        x, y = 0, 0
        for point in self.points:
            x += point.x
            y += point.y
        self._centerpoint = x/2, y/2
        return self._centerpoint

    def calculate_initial_amount(self, init_loc: tuple | list) -> float:
        # for extendability purposes
        # the amount in LineCells dont change for this task
        pass

    def update_amount(self):
        # for extendability purposes
        # the amount in LineCells dont change for this task
        pass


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

    def register(self, kind: str, cell_type: Cell) -> None:
        '''method to later extend functionality to other CellTypes'''
        self._kind[kind] = cell_type

    def create(self, kind: str, index, points) -> TriangleCell | LineCell:
        return self._kind[kind](index, points)

    def __call__(self, *args, **kwds) -> TriangleCell | LineCell:
        return self.create(*args, **kwds)

from src.meshObjects import Point
import pytest

@pytest.mark.parametrize('index, x, y,exp',[
                         (0.5,0.35,0.45,(0.5,0.35,0.45)),
                         (0,0,0,(0,0,0)),
                         (10,-1,1,(10,-1,1))])
def test_constructor(index,x,y,exp):
    '''test if the x attribute is being initiated correctly'''
    point = Point(index,x,y)
    assert (point.index,point.x,point.y) == exp, 'x value is not correct'



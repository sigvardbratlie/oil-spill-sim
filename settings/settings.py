# initial settings
MESHFILE = 'resources/bay.msh' # location of meshfile relative to root

# function for flow field calculation
def flowfunction(x, y):
    return y - 0.2*x, -x

#Fishing zone must be rectangular
fishing_zone = {'anchor_point' : (0,0),
                'width' : 0.45,
                'height' : 0.2}


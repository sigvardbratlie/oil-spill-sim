from src.solver import Solver

main = Solver('resources/bay.msh')
# main.plot() # works
main.animate(20, 4, deltatime=0.006)
from src.solver import Solver

if __name__ == '__main__':
    main = Solver('resources/bay.msh')
    # main.plot() # works
    main.animate(20, 4, deltatime=0.006)
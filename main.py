from src.solver import Solver
import config

if __name__ == '__main__':
    for cfg in config.presets:
        main = Solver(cfg)
        main.run()
        break
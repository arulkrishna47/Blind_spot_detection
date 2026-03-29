import numpy as np

def find_blind_spots(map_grid, coverage):
    blind = np.zeros_like(map_grid)

    for x in range(map_grid.shape[0]):
        for y in range(map_grid.shape[1]):
            if map_grid[x][y] == 0 and coverage[x][y] == 0:
                blind[x][y] = 1

    return blind
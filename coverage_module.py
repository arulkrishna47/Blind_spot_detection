import math
import numpy as np

def is_visible(cam, x, y):
    dx = x - cam["x"]
    dy = y - cam["y"]

    distance = math.sqrt(dx**2 + dy**2)
    if distance > cam["range"]:
        return False

    angle = math.degrees(math.atan2(dy, dx))
    diff = (angle - cam["angle"] + 180) % 360 - 180

    return abs(diff) <= cam["fov"]/2


def calculate_coverage(map_grid, cameras):
    size = map_grid.shape[0]
    coverage = np.zeros_like(map_grid)

    for x in range(size):
        for y in range(size):
            if map_grid[x][y] == 1:
                continue

            for cam in cameras:
                if is_visible(cam, x, y):
                    coverage[x][y] = 1
                    break

    return coverage
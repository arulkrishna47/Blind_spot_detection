import cv2
import numpy as np

def load_map(image_path, size=100):
    img = cv2.imread(image_path, 0)
    img = cv2.resize(img, (size, size))
    _, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

    grid = np.zeros((size, size))

    for i in range(size):
        for j in range(size):
            if binary[i][j] == 0:
                grid[i][j] = 1
            else:
                grid[i][j] = 0

    return grid
import cv2
import numpy as np

def create_visual_map(map_grid, coverage, blind_map, cameras):
    size = map_grid.shape[0]
    visual = np.zeros((size, size, 3), dtype=np.uint8)

    for x in range(size):
        for y in range(size):
            if map_grid[x][y] == 1:
                visual[x][y] = [0, 0, 0]  # wall
            else:
                if coverage[x][y] == 1:
                    visual[x][y] = [0, 255, 0]  # covered
                elif blind_map[x][y] == 1:
                    visual[x][y] = [0, 0, 255]  # blind
                else:
                    visual[x][y] = [255, 255, 255]

    # Draw cameras
    for cam in cameras:
        cv2.circle(visual, (cam["y"], cam["x"]), 2, (255, 0, 0), -1)

    visual = cv2.resize(visual, (600, 600))

    # Add labels / legend
    cv2.rectangle(visual, (10, 10), (20, 20), (0,255,0), -1)
    cv2.putText(visual, "Covered Area", (30, 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1)

    cv2.rectangle(visual, (10, 40), (20, 50), (0,0,255), -1)
    cv2.putText(visual, "Blind Spot", (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1)

    cv2.rectangle(visual, (10, 70), (20, 80), (0,0,0), -1)
    cv2.putText(visual, "Wall", (30, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1)

    cv2.rectangle(visual, (10, 100), (20, 110), (255,0,0), -1)
    cv2.putText(visual, "Camera", (30, 110),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1)

    cv2.imshow("Visual Coverage Map", visual)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
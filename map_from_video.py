import cv2
import numpy as np

def generate_map(video_path):
    cap = cv2.VideoCapture(video_path)
    fgbg = cv2.createBackgroundSubtractorMOG2()

    motion_map = None
    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.resize(frame, (400, 400))
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        fgmask = fgbg.apply(gray)

        if motion_map is None:
            motion_map = np.zeros_like(fgmask, dtype=np.float32)

        motion_map += fgmask
        frame_count += 1

    cap.release()

    motion_map = motion_map / frame_count

    _, binary = cv2.threshold(motion_map.astype(np.uint8), 25, 255, cv2.THRESH_BINARY)

    kernel = np.ones((5,5), np.uint8)
    binary = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)

    floorplan = cv2.bitwise_not(binary)

    cv2.imwrite("generated/floorplan.png", floorplan)

    # Convert to grid
    grid = cv2.resize(floorplan, (100, 100))
    grid_map = np.zeros((100, 100))

    for i in range(100):
        for j in range(100):
            if grid[i][j] < 128:
                grid_map[i][j] = 1
            else:
                grid_map[i][j] = 0

    np.save("generated/grid_map.npy", grid_map)

    print("Map generated from video!")
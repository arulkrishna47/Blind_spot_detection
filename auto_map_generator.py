import cv2
import numpy as np

def generate_map_from_video(video_path, output_image, output_map, size=100):
    cap = cv2.VideoCapture(video_path)

    fgbg = cv2.createBackgroundSubtractorMOG2()

    motion_accumulator = None

    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.resize(frame, (400, 400))
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        fgmask = fgbg.apply(gray)

        if motion_accumulator is None:
            motion_accumulator = np.zeros_like(fgmask)

        motion_accumulator += fgmask

        frame_count += 1

    cap.release()

    # Normalize motion
    motion_accumulator = motion_accumulator / frame_count

    # Threshold → walkable areas
    _, binary = cv2.threshold(motion_accumulator.astype(np.uint8), 25, 255, cv2.THRESH_BINARY)

    # Clean noise
    kernel = np.ones((5,5), np.uint8)
    binary = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)

    # Save floorplan image
    floorplan = cv2.bitwise_not(binary)
    cv2.imwrite(output_image, floorplan)

    # Convert to grid map
    resized = cv2.resize(floorplan, (size, size))
    grid = np.zeros((size, size))

    for i in range(size):
        for j in range(size):
            if resized[i][j] < 128:
                grid[i][j] = 1  # wall
            else:
                grid[i][j] = 0  # floor

    np.save(output_map, grid)

    print("Auto floorplan + map generated!")
import numpy as np
from map_from_video import generate_map
from camera_module import load_cameras
from coverage_module import calculate_coverage
from blindspot_module import find_blind_spots
from visualization import create_visual_map

def main():
    video_path = "input/video.mp4"

    # Step 1: Generate map from video
    generate_map(video_path)

    # Step 2: Load generated grid map
    map_grid = np.load("generated/grid_map.npy")

    # Step 3: Load cameras
    cameras = load_cameras("data/cameras.json")

    # Step 4: Calculate coverage
    coverage = calculate_coverage(map_grid, cameras)

    # Step 5: Find blind spots
    blind_map = find_blind_spots(map_grid, coverage)

    # Step 6: Show visual map
    create_visual_map(map_grid, coverage, blind_map, cameras)

if __name__ == "__main__":
    main()  
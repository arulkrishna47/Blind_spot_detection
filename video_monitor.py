import cv2
from person_detection import detect_people
from visualization import create_visual_map
from tracking import calculate_speed
from snatching_detection import detect_snatching

def monitor_video(video_path, map_grid, coverage, blind_map, cameras):
    cap = cv2.VideoCapture(video_path)

    prev_positions = []

    map_h, map_w = map_grid.shape

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_h, frame_w = frame.shape[:2]

        people, boxes = detect_people(frame)

        speeds = calculate_speed(prev_positions, people) if prev_positions else []

        if detect_snatching(people, speeds):
            print("ALERT: Possible Chain Snatching Detected")

        visual_map = create_visual_map(map_grid, coverage, blind_map, cameras)

        for (x, y, w, h) in boxes:
            cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)

            cx = x + w//2
            cy = y + h//2

            map_x = int(cx / frame_w * map_w)
            map_y = int(cy / frame_h * map_h)

            if map_x < map_h and map_y < map_w:
                cv2.circle(visual_map, (map_y*5, map_x*5), 5, (0,255,255), -1)

                if blind_map[map_x][map_y] == 1:
                    print("Person in Blind Spot")

        prev_positions = people

        cv2.imshow("Video", frame)
        cv2.imshow("Coverage Map", visual_map)

        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
import cv2

hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

def detect_people(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    boxes, _ = hog.detectMultiScale(gray)

    people = []
    for (x, y, w, h) in boxes:
        cx = x + w//2
        cy = y + h//2
        people.append((cx, cy))

    return people, boxes
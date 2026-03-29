import math

def calculate_speed(prev, curr):
    speeds = []

    for p, c in zip(prev, curr):
        dx = c[0] - p[0]
        dy = c[1] - p[1]
        speed = math.sqrt(dx**2 + dy**2)
        speeds.append(speed)

    return speeds
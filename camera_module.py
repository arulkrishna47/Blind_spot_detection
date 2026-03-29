import json

def load_cameras(path):
    with open(path) as f:
        return json.load(f)
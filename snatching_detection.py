def detect_snatching(people_positions, speeds):
    if len(people_positions) >= 2:
        for s in speeds:
            if s > 20:
                return True
    return False
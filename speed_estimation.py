import math

class SpeedEstimator:
    def __init__(self, focal_length, known_width):
        self.focal_length = focal_length
        self.known_width = known_width
        self.last_positions = {}

    def process_frame(self, frame, detections):
        updated = []
        for idx, (x1, y1, x2, y2, label, conf) in enumerate(detections):
            center = ((x1 + x2) // 2, (y1 + y2) // 2)
            obj_id = idx  # Simplified tracking ID

            if obj_id in self.last_positions:
                dx = center[0] - self.last_positions[obj_id][0]
                dy = center[1] - self.last_positions[obj_id][1]
                distance = math.sqrt(dx ** 2 + dy ** 2)
                speed = distance * 0.1  # mock conversion to km/h
            else:
                speed = 0

            self.last_positions[obj_id] = center
            updated.append({'id': obj_id, 'bbox': (x1, y1, x2, y2), 'speed': speed, 'label': label})
        return updated

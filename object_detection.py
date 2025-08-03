from ultralytics import YOLO

class VehicleDetector:
    def __init__(self, model_path):
        self.model = YOLO(model_path)

    def detect(self, frame):
        results = self.model.predict(frame, conf=0.5, classes=[2, 5, 7], verbose=False)
        detections = []
        for box in results[0].boxes.data:
            x1, y1, x2, y2, conf, cls = box.cpu().numpy()
            label = self.model.names[int(cls)]
            detections.append((int(x1), int(y1), int(x2), int(y2), label, float(conf)))
        return detections

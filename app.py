import base64
from io import BytesIO

import uvicorn
from fastapi import FastAPI
from PIL import Image
from pydantic import BaseModel
from ultralytics import YOLO

app = FastAPI()

yolov12_detector = YOLO('./models/yolov12n.pt')


class DetectRequest(BaseModel):
    image: str
    size: int = 640
    conf_thres: float = 0.3
    iou_thres: float = 0.5


def serialize_detections(results):
    detections = []
    for result in results:
        boxes = result.boxes
        if boxes is None or len(boxes) == 0:
            continue
        for i in range(len(boxes)):
            box = boxes[i]
            detections.append({
                "bbox": [int(v) for v in box.xyxy[0].tolist()],
                "score": float(box.conf[0]),
                "class_id": int(box.cls[0]),
            })
    return detections


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/detect")
def detect(request: DetectRequest):
    img = Image.open(
        BytesIO(base64.b64decode(request.image.encode('ascii')))
    ).convert("RGB")

    results = yolov12_detector(img)
    return {"detections": serialize_detections(results)}


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)

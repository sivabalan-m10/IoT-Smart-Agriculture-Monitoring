from io import BytesIO

from PIL import Image
from ultralytics import YOLO


def predict_image(image_bytes: bytes, weights_path: str):
    """Run inference using project-trained YOLO weights.

    The weights must be trained for the leaf-disease classes used by this project.
    Returns an annotated RGB image and a list of detection dictionaries.
    """
    image = Image.open(BytesIO(image_bytes)).convert("RGB")
    model = YOLO(weights_path)
    results = model.predict(source=image, verbose=False)

    detections = []
    for result in results:
        names = result.names
        if result.boxes is None:
            continue
        for box in result.boxes:
            class_id = int(box.cls.item())
            confidence = float(box.conf.item())
            xyxy = [round(float(v), 2) for v in box.xyxy[0].tolist()]
            detections.append(
                {
                    "class": names.get(class_id, str(class_id)),
                    "confidence": round(confidence, 4),
                    "box_xyxy": xyxy,
                }
            )

    annotated = results[0].plot()
    annotated_rgb = Image.fromarray(annotated[:, :, ::-1])
    return annotated_rgb, detections

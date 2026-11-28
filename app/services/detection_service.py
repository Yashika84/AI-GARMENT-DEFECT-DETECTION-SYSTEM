
from pathlib import Path
from app.services.model_service import get_model

# Get the already-loaded YOLO model
model = get_model()


def detect_defects(image_path):
    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    # Run detection for Hole and Stain only
    results = model.predict(
        source=str(image_path),
        conf=0.15,
        imgsz=960,
        augment=True,
        max_det=100,
        classes=[0, 1],
        verbose=False
    )

    detections = []

    for result in results:
        boxes = result.boxes

        if boxes is None:
            continue

        for box in boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])

            class_name = model.names[class_id]

            # Apply separate confidence thresholds
            if class_name == "Hole" and confidence < 0.25:
                continue

            if class_name == "Stain" and confidence < 0.15:
                continue

            coordinates = box.xyxy[0].tolist()

            detections.append({
                "defect_type": class_name,
                "confidence": round(confidence, 4),
                "coordinates": [
                    round(value, 2) for value in coordinates
                ]
            })

    return detections


# --------------------------------------------------
# CODE EXPLANATION
# --------------------------------------------------
# 1. Loads the YOLO model from model_service.py.
# 2. Accepts an image path.
# 3. Detects Hole and Stain defects.
# 4. Applies separate confidence thresholds.
# 5. Extracts defect names, confidence scores,
#    and bounding-box coordinates.
# 6. Returns the detection information as a list.
# --------------------------------------------------

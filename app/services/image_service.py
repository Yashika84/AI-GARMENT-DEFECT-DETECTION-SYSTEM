
from pathlib import Path
import cv2


# Locate the predictions folder
BASE_DIR = Path(__file__).resolve().parent.parent.parent
PREDICTION_DIR = BASE_DIR / "predictions"

PREDICTION_DIR.mkdir(exist_ok=True)


def annotate_image(image_path, detections):

    image_path = Path(image_path)

    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError("Unable to read the uploaded image.")

    for detection in detections:

        defect_type = detection["defect_type"]
        confidence = detection["confidence"]

        x1, y1, x2, y2 = map(
            int, detection["coordinates"]
        )

        # Choose marking color for each defect
        if defect_type == "Hole":
            color = (0, 0, 255)       # Red

        elif defect_type == "Stain":
            color = (0, 165, 255)     # Orange

        else:
            color = (255, 0, 0)       # Blue

        # Draw a large bounding box
        cv2.rectangle(
            image,
            (x1, y1),
            (x2, y2),
            color,
            4
        )

        # Create defect label
        label = f"{defect_type} {confidence * 100:.1f}%"

        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 0.8
        thickness = 2

        (text_width, text_height), baseline = cv2.getTextSize(
            label, font, font_scale, thickness
        )

        label_y = max(y1, text_height + 12)

        # Draw label background
        cv2.rectangle(
            image,
            (x1, label_y - text_height - 10),
            (x1 + text_width + 10, label_y + baseline),
            color,
            -1
        )

        # Draw white label text
        cv2.putText(
            image,
            label,
            (x1 + 5, label_y - 5),
            font,
            font_scale,
            (255, 255, 255),
            thickness
        )

    # Save annotated image
    output_path = PREDICTION_DIR / (
        f"{image_path.stem}_annotated.jpg"
    )

    success = cv2.imwrite(str(output_path), image)

    if not success:
        raise ValueError("Unable to save annotated image.")

    return output_path


# --------------------------------------------------
# CODE EXPLANATION
# --------------------------------------------------
# 1. Opens the uploaded garment image.
# 2. Draws bounding boxes around detected defects.
# 3. Uses red for Holes and orange for Stains.
# 4. Displays the defect name and confidence score.
# 5. Saves the marked image in the predictions folder.
# 6. Returns the saved image path.
# --------------------------------------------------


from sqlalchemy import text

from app.database.connection import engine


# Map YOLO class names to MySQL defect IDs
DEFECT_TYPE_IDS = {
    "Hole": 1,
    "Stain": 2,
    "Broken_Stitch": 3,
    "Broken Stitch": 3
}


def save_detection_results(
    image_name,
    detections,
    garment_id=1
):

    with engine.begin() as connection:

        # Create a new inspection
        inspection_result = connection.execute(
            text("""
                INSERT INTO inspections
                (
                    garment_id,
                    inspection_date,
                    inspection_status,
                    overall_result
                )
                VALUES
                (
                    :garment_id,
                    CURDATE(),
                    'Completed',
                    :overall_result
                )
            """),
            {
                "garment_id": garment_id,
                "overall_result": (
                    "Defects Found" if detections else "No Defects"
                )
            }
        )

        inspection_id = inspection_result.lastrowid

        # Save uploaded image information
        image_result = connection.execute(
            text("""
                INSERT INTO images
                (
                    inspection_id,
                    image_path,
                    captured_at
                )
                VALUES
                (
                    :inspection_id,
                    :image_path,
                    NOW()
                )
            """),
            {
                "inspection_id": inspection_id,
                "image_path": f"uploads/{image_name}"
            }
        )

        image_id = image_result.lastrowid

        saved_defects = []

        # Save every detected defect
        for detection in detections:

            defect_name = detection["defect_type"]

            if defect_name not in DEFECT_TYPE_IDS:
                raise ValueError(
                    f"Unknown defect type: {defect_name}"
                )

            defect_type_id = DEFECT_TYPE_IDS[defect_name]

            confidence = round(
                detection["confidence"] * 100, 2
            )

            x1, y1, x2, y2 = detection["coordinates"]

            width = x2 - x1
            height = y2 - y1

            # Get severity from defect_types table
            severity = connection.execute(
                text("""
                    SELECT severity_level
                    FROM defect_types
                    WHERE defect_type_id = :defect_type_id
                """),
                {"defect_type_id": defect_type_id}
            ).scalar_one_or_none()

            if severity is None:
                raise ValueError(
                    f"Severity not found for {defect_name}"
                )

            # Save defect detection
            defect_result = connection.execute(
                text("""
                    INSERT INTO defect_detections
                    (
                        image_id,
                        defect_type_id,
                        confidence,
                        severity,
                        location,
                        detected_at
                    )
                    VALUES
                    (
                        :image_id,
                        :defect_type_id,
                        :confidence,
                        :severity,
                        :location,
                        NOW()
                    )
                """),
                {
                    "image_id": image_id,
                    "defect_type_id": defect_type_id,
                    "confidence": confidence,
                    "severity": severity,
                    "location": f"x={x1:.2f}, y={y1:.2f}"
                }
            )

            defect_id = defect_result.lastrowid

            # Save bounding box coordinates
            connection.execute(
                text("""
                    INSERT INTO annotations
                    (
                        defect_id,
                        x_coordinate,
                        y_coordinate,
                        width,
                        height
                    )
                    VALUES
                    (
                        :defect_id,
                        :x,
                        :y,
                        :width,
                        :height
                    )
                """),
                {
                    "defect_id": defect_id,
                    "x": x1,
                    "y": y1,
                    "width": width,
                    "height": height
                }
            )

            # Save model prediction
            connection.execute(
                text("""
                    INSERT INTO model_predictions
                    (
                        defect_id,
                        prediction_result,
                        confidence_score,
                        prediction_time
                    )
                    VALUES
                    (
                        :defect_id,
                        :prediction_result,
                        :confidence,
                        NOW()
                    )
                """),
                {
                    "defect_id": defect_id,
                    "prediction_result": defect_name,
                    "confidence": confidence
                }
            )

            saved_defects.append({
                "defect_id": defect_id,
                "defect_type": defect_name,
                "confidence": confidence
            })

    return {
        "inspection_id": inspection_id,
        "image_id": image_id,
        "saved_defects": saved_defects,
        "total_saved": len(saved_defects)
    }

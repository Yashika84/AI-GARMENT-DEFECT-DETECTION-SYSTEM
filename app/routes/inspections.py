
from pathlib import Path
from fastapi import APIRouter, HTTPException
from sqlalchemy import text

from app.database.connection import engine

router = APIRouter()


@router.get("/inspections/{inspection_id}")
def get_inspection(inspection_id: int):

    with engine.connect() as connection:

        inspection = connection.execute(
            text("""
                SELECT
                    i.inspection_id,
                    i.garment_id,
                    i.user_id,
                    i.inspection_date,
                    i.inspection_status,
                    i.overall_result,
                    g.garment_code,
                    g.garment_type,
                    g.fabric_type,
                    g.color,
                    g.size
                FROM inspections i
                JOIN garments g
                    ON i.garment_id = g.garment_id
                WHERE i.inspection_id = :inspection_id
            """),
            {"inspection_id": inspection_id}
        ).mappings().first()

        if inspection is None:
            raise HTTPException(
                status_code=404,
                detail="Inspection not found."
            )

        images = connection.execute(
            text("""
                SELECT image_id, image_path, image_side, captured_at
                FROM images
                WHERE inspection_id = :inspection_id
            """),
            {"inspection_id": inspection_id}
        ).mappings().all()

        image_results = []

        for image in images:

            defects = connection.execute(
                text("""
                    SELECT
                        d.defect_id,
                        dt.defect_name,
                        d.confidence,
                        d.severity,
                        d.location,
                        d.detected_at,
                        a.x_coordinate,
                        a.y_coordinate,
                        a.width,
                        a.height,
                        mp.prediction_result,
                        mp.confidence_score
                    FROM defect_detections d
                    JOIN defect_types dt
                        ON d.defect_type_id = dt.defect_type_id
                    LEFT JOIN annotations a
                        ON d.defect_id = a.defect_id
                    LEFT JOIN model_predictions mp
                        ON d.defect_id = mp.defect_id
                    WHERE d.image_id = :image_id
                """),
                {"image_id": image["image_id"]}
            ).mappings().all()

            image_results.append({
                "image_id": image["image_id"],
                "image_path": image["image_path"],
                "image_side": image["image_side"],
                "captured_at": (
                    image["captured_at"].isoformat()
                    if image["captured_at"] else None
                ),
                "defects": [dict(defect) for defect in defects]
            })

    result = dict(inspection)

    if result["inspection_date"]:
        result["inspection_date"] = result["inspection_date"].isoformat()

    return {
        "status": "success",
        "inspection": result,
        "images": image_results
    }
    
    
@router.get("/garments/{garment_id}/inspections")
def get_garment_inspection_history(garment_id: int):

    with engine.connect() as connection:

        # Check whether garment exists
        garment = connection.execute(
            text("""
                SELECT garment_id, garment_code
                FROM garments
                WHERE garment_id = :garment_id
            """),
            {"garment_id": garment_id}
        ).mappings().first()

        if garment is None:
            raise HTTPException(
                status_code=404,
                detail="Garment ID not found."
            )

        # Retrieve all inspections of this garment
        inspections = connection.execute(
            text("""
                SELECT
                    inspection_id,
                    garment_id,
                    inspection_date,
                    inspection_status,
                    overall_result
                FROM inspections
                WHERE garment_id = :garment_id
                ORDER BY inspection_id DESC
            """),
            {"garment_id": garment_id}
        ).mappings().all()

    history = []

    for inspection in inspections:
        item = dict(inspection)

        if item["inspection_date"]:
            item["inspection_date"] = item["inspection_date"].isoformat()

        history.append(item)

    return {
        "status": "success",
        "garment": dict(garment),
        "total_inspections": len(history),
        "inspection_history": history
    }
    
    



@router.get("/images/{image_id}")
def get_inspection_image(image_id: int):

    with engine.connect() as connection:

        image = connection.execute(
            text("""
                SELECT
                    image_id,
                    inspection_id,
                    image_path,
                    image_side,
                    captured_at
                FROM images
                WHERE image_id = :image_id
            """),
            {"image_id": image_id}
        ).mappings().first()

        if image is None:
            raise HTTPException(
                status_code=404,
                detail="Image not found."
            )

    original_filename = Path(image["image_path"]).name
    annotated_filename = (
        Path(original_filename).stem + "_annotated.jpg"
    )

    return {
        "status": "success",
        "image_id": image["image_id"],
        "inspection_id": image["inspection_id"],
        "original_image": f"/uploads/{original_filename}",
        "annotated_image": f"/predictions/{annotated_filename}",
        "image_side": image["image_side"],
        "captured_at": (
            image["captured_at"].isoformat()
            if image["captured_at"] else None
        )
    }
    
    
@router.get("/garments/{garment_id}/summary")
def get_garment_inspection_summary(garment_id: int):

    with engine.connect() as connection:

        # Check whether garment exists
        garment = connection.execute(
            text("""
                SELECT garment_id, garment_code
                FROM garments
                WHERE garment_id = :garment_id
            """),
            {"garment_id": garment_id}
        ).mappings().first()

        if garment is None:
            raise HTTPException(
                status_code=404,
                detail="Garment ID not found."
            )

        # Get inspection statistics
        inspection_stats = connection.execute(
            text("""
                SELECT
                    COUNT(*) AS total_inspections,
                    SUM(
                        CASE WHEN inspection_status = 'Completed'
                        THEN 1 ELSE 0 END
                    ) AS completed_inspections,
                    SUM(
                        CASE WHEN inspection_status = 'Pending'
                        THEN 1 ELSE 0 END
                    ) AS pending_inspections
                FROM inspections
                WHERE garment_id = :garment_id
            """),
            {"garment_id": garment_id}
        ).mappings().first()

        # Get defect statistics
        defect_stats = connection.execute(
            text("""
                SELECT
                    COUNT(d.defect_id) AS total_defects,
                    SUM(
                        CASE WHEN dt.defect_name = 'Hole'
                        THEN 1 ELSE 0 END
                    ) AS hole_count,
                    SUM(
                        CASE WHEN dt.defect_name = 'Stain'
                        THEN 1 ELSE 0 END
                    ) AS stain_count,
                    SUM(
                        CASE WHEN dt.defect_name IN
                        ('Broken Stitch', 'Broken_Stitch')
                        THEN 1 ELSE 0 END
                    ) AS broken_stitch_count
                FROM inspections i
                JOIN images img
                    ON i.inspection_id = img.inspection_id
                JOIN defect_detections d
                    ON img.image_id = d.image_id
                JOIN defect_types dt
                    ON d.defect_type_id = dt.defect_type_id
                WHERE i.garment_id = :garment_id
            """),
            {"garment_id": garment_id}
        ).mappings().first()

    return {
        "status": "success",
        "garment": dict(garment),
        "inspection_summary": dict(inspection_stats),
        "defect_summary": dict(defect_stats)
    }


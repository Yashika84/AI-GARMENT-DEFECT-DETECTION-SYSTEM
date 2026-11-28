
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, HTTPException, Form

from app.services.detection_service import detect_defects
from app.services.image_service import annotate_image
from app.services.database_service import save_detection_results

from sqlalchemy import text
from app.database.connection import engine


router = APIRouter()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


@router.post("/detect")
async def detect_garment(
    file: UploadFile = File(...),
    garment_id: int = Form(...)
):
    extension = Path(file.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, JPEG and PNG images are allowed."
        )

    image_name = f"{uuid4().hex}{extension}"
    image_path = UPLOAD_DIR / image_name

    try:
        # Read uploaded image with 10 MB size limit
        contents = await file.read(MAX_FILE_SIZE + 1)

        if len(contents) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="Image size must not exceed 10 MB."
            )

        if not contents:
            raise HTTPException(
                status_code=400,
                detail="Uploaded image is empty."
            )

        # Save uploaded image
        image_path.write_bytes(contents)

        # Check whether garment exists
        with engine.connect() as connection:
            garment = connection.execute(
                text("""
                    SELECT garment_id
                    FROM garments
                    WHERE garment_id = :garment_id
                """),
                {"garment_id": garment_id}
            ).first()

        if garment is None:
            raise HTTPException(
                status_code=404,
                detail="Garment ID not found."
            )

        # Detect garment defects
        detections = detect_defects(image_path)

        # Generate annotated image
        annotated_path = annotate_image(
            image_path,
            detections
        )

        # Save results in MySQL
        database_result = save_detection_results(
            image_name=image_name,
            detections=detections,
            garment_id=garment_id
        )

        return {
            "status": "success",
            "garment_id": garment_id,
            "filename": image_name,
            "total_defects": len(detections),
            "detections": detections,
            "annotated_image": f"/predictions/{annotated_path.name}",
            "database": database_result
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:
        await file.close()

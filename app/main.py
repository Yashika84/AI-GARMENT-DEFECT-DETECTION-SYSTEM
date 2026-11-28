

from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.routes.health import router as health_router
from app.routes.detection import router as detection_router
from app.routes.inspections import router as inspection_router


app = FastAPI(
    title="AI Garment Defect Detection System",
    description="Backend API for detecting garment defects using YOLO",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

BASE_DIR = Path(__file__).resolve().parent.parent

UPLOAD_DIR = BASE_DIR / "uploads"
PREDICTION_DIR = BASE_DIR / "predictions"

UPLOAD_DIR.mkdir(exist_ok=True)
PREDICTION_DIR.mkdir(exist_ok=True)

# Serve original uploaded images
app.mount(
    "/uploads",
    StaticFiles(directory=str(UPLOAD_DIR)),
    name="uploads"
)

# Serve YOLO annotated images
app.mount(
    "/predictions",
    StaticFiles(directory=str(PREDICTION_DIR)),
    name="predictions"
)

# Register API routes
app.include_router(health_router)
app.include_router(detection_router)
app.include_router(inspection_router)


@app.get("/")
def home():
    return {
        "status": "success",
        "message": "AI Garment Defect Detection Backend is running"
    }






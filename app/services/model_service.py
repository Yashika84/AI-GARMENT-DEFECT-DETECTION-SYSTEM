from pathlib import Path
from ultralytics import YOLO

# Locate the trained YOLO model
BASE_DIR = Path(__file__).resolve().parent.parent.parent
MODEL_PATH = BASE_DIR / "model" / "best.pt"

# Check whether the model exists
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"YOLO model not found at: {MODEL_PATH}"
    )

# Load the trained YOLO model
model = YOLO(str(MODEL_PATH))


def get_model():
    return model


# --------------------------------------------------
# CODE EXPLANATION
# --------------------------------------------------
# 1. Imports the YOLO library.
# 2. Finds best.pt inside the backend/model folder.
# 3. Checks whether the trained model file exists.
# 4. Loads the YOLO model into memory.
# 5. Provides get_model() so other backend files
#    can access the loaded model.
# --------------------------------------------------
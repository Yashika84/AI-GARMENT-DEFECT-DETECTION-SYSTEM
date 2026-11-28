

from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "success",
        "message": "AI Garment Defect Detection API is working"
    }


# --------------------------------------------------
# CODE EXPLANATION
# --------------------------------------------------
# 1. Creates a separate router for health-check APIs.
# 2. Defines the /health endpoint.
# 3. Returns a message confirming that the API is working.
# --------------------------------------------------

 #This file will help us check whether your backend is operational.
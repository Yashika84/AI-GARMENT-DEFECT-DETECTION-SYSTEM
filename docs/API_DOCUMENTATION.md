
# AI Garment Defect Detection - API Guide

## Backend URL
http://127.0.0.1:8000

## Swagger Documentation
http://127.0.0.1:8000/docs

## 1. Health Check
GET /health

Checks whether the backend is running.

## 2. Detect Garment Defects
POST /detect

Request type: multipart/form-data

Parameters:
- file: JPG, JPEG or PNG image (maximum 10 MB)
- garment_id: Integer

Returns:
- Detection results
- Defect confidence
- Defect coordinates
- Annotated image URL
- Database record IDs

## 3. Get Inspection
GET /inspections/{inspection_id}

Returns inspection details, garment information,
images, defects and predictions.

## 4. Get Garment Inspection History
GET /garments/{garment_id}/inspections

Returns all inspections for a garment.

## 5. Get Inspection Image
GET /images/{image_id}

Returns original and annotated image URLs.

## 6. Get Garment Summary
GET /garments/{garment_id}/summary

Returns inspection counts and defect counts.

## Important
The frontend must communicate with FastAPI.
It must not connect directly to MySQL.

During local development, the backend must be running
for the frontend to access these APIs.

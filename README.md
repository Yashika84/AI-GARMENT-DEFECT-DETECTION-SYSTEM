# AI Garment Defect Detection System
### An AI-Powered Backend for Automated Garment Quality Inspection

## Overview

The **AI Garment Defect Detection System** is a computer vision-based project designed to automate the identification of defects in garments using Artificial Intelligence and Deep Learning.

Traditional garment quality inspection often requires manual examination, which can be time-consuming and may lead to inconsistent results. This project aims to make the inspection process faster, more efficient, and more consistent through automated image-based defect detection.

The backend is developed using **Python and FastAPI**, with a **YOLO-based object detection model** for identifying garment defects. It also includes database components to support the management of garment inspection-related information.

## Key Features

- **AI-Based Defect Detection:** Uses a YOLO object detection model to analyze garment images.
- **Garment Image Analysis:** Processes uploaded images to identify visible defects.
- **Defect Identification:** Focuses on detecting defects such as holes and stains.
- **Visual Detection Results:** Generates prediction outputs with bounding boxes to highlight detected defects.
- **REST API Integration:** Provides backend API endpoints through FastAPI.
- **Database Integration:** Includes database connection, models, and CRUD operations for inspection-related data.
- **API Documentation:** Supports interactive API documentation through Swagger UI.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| AI / Deep Learning | YOLO |
| Computer Vision | OpenCV |
| Data Processing | NumPy |
| Database | MySQL |
| ORM / Database Operations | SQLAlchemy |
| API Testing | Swagger UI |

## Project Architecture

The backend is organized into separate modules to make the application easier to maintain and extend.

```text
AI-GARMENT-BACKEND/
│
├── app/
│   ├── database/
│   │   ├── connection.py
│   │   ├── crud.py
│   │   └── models.py
│   │
│   ├── routes/
│   │   ├── detection.py
│   │   ├── garments.py
│   │   ├── health.py
│   │   └── inspections.py
│   │
│   ├── schemas/
│   │
│   ├── services/
│   │
│   ├── config.py
│   └── main.py
│
├── model/
│   └── YOLO model files
│
├── predictions/
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: The architecture above represents the main application structure. Additional files may exist in the repository.*

## How It Works

1. **Image Input:** A garment image is provided to the backend for inspection.
2. **Image Processing:** The image is processed using computer vision tools.
3. **AI Prediction:** The YOLO model analyzes the image and identifies potential defects.
4. **Defect Localization:** Detected defects are highlighted using bounding boxes.
5. **Prediction Output:** The detection results are made available through the backend API.
6. **Database Operations:** Database components support the storage and management of relevant application information.

## Backend API

The backend uses FastAPI to expose REST API endpoints.

The application includes route modules for:

- **Detection:** Handles garment defect detection functionality.
- **Garments:** Provides garment-related API functionality.
- **Inspections:** Handles inspection-related operations.
- **Health:** Provides application health-check functionality.

### Interactive API Documentation

FastAPI provides automatically generated API documentation.

After starting the backend, open:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

These interfaces can be used to explore and test the available API endpoints.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Backend Folder

```bash
cd AI-GARMENT-BACKEND
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the backend root directory and configure the required database credentials and application settings.

**Important:** Never commit `.env` files, database passwords, API keys, or other sensitive credentials to GitHub.

### 7. Start the FastAPI Server

```bash
uvicorn app.main:app --reload
```

### 8. Access the API

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

## Testing

The project includes a `tests` directory and separate testing scripts for backend and model-related functionality.

API endpoints and model predictions can be tested independently to help verify application behavior.

## Project Objectives

- Reduce dependency on manual garment inspection.
- Explore the practical application of AI in the textile and garment industry.
- Improve the efficiency of defect identification.
- Build a modular backend that can be integrated with a frontend application.
- Provide a foundation for future improvements in automated quality control.

## Future Enhancements

- Improve detection accuracy across different garment types and defect categories.
- Expand defect classification to include additional stitching and fabric-related defects.
- Enhance prediction visualization and inspection reporting.
- Integrate the backend with a complete frontend dashboard.
- Extend database functionality for inspection history and reporting.
- Explore real-time garment inspection capabilities.

## Project Significance

This project demonstrates the application of computer vision and deep learning to a practical industrial problem.

It combines AI-based image analysis, backend API development, and database integration to explore how automated quality inspection can support the garment manufacturing industry.

## Author

**Developed as an AI-based garment quality inspection project.**

**Domain:** Artificial Intelligence | Computer Vision | Deep Learning | Backend Development

---

*This project is developed for educational and practical exploration of AI-powered garment defect detection.*


from app.services.detection_service import detect_defects

image_path = input("Enter the full path of your garment image: ")

try:
    detections = detect_defects(image_path)

    print("\nDETECTION RESULTS")
    print("------------------------")

    if not detections:
        print("No defects detected.")

    for index, detection in enumerate(detections, start=1):
        print(f"\nDefect {index}")
        print("Type:", detection["defect_type"])
        print("Confidence:", detection["confidence"])
        print("Coordinates:", detection["coordinates"])

except Exception as error:
    print("Error:", error)

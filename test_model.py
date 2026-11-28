from app.services.model_service import get_model

model = get_model()

print("YOLO model loaded successfully!")

print("Model classes:")
print(model.names)
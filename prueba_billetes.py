from ultralytics import YOLO

model = YOLO("runs/detect/billetes_yolov8n1/weights/best.pt")

model.predict(
    source="nuevos_billetes",
    conf=0.25,
    imgsz=1024,
    save=True,
    name="prueba_billetes_imgsz1024"
)

print("Prueba finalizada. Revisa runs/detect/prueba_billetes_imgsz1024")
from ultralytics import YOLO

if __name__ == "__main__":

    model = YOLO("yolov8n.pt")

    model.train(
        data="Banknotes Peruvian.v3i.yolov8/data.yaml",
        epochs=30,
        imgsz=416,
        batch=8,
        device=0,
        workers=0,
        name="billetes_yolov8n1"
    )
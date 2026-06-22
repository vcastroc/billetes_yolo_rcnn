from ultralytics import YOLO
import cv2
import time

model = YOLO("runs/detect/billetes_yolov8n1/weights/best.pt")

cap = cv2.VideoCapture(0)

fps_total = 0
contador = 0

while True:
    inicio = time.time()

    ret, frame = cap.read()
    if not ret:
        break

    results = model.predict(
        frame,
        conf=0.80,
        imgsz=832,
        verbose=False
    )

    annotated_frame = results[0].plot()

    fin = time.time()
    fps = 1 / (fin - inicio)

    fps_total += fps
    contador += 1

    cv2.putText(
        annotated_frame,
        f"FPS: {fps:.2f}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("YOLOv8 - Deteccion de Billetes Peruanos", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

if contador > 0:
    print(f"FPS promedio: {fps_total / contador:.2f}")
from ultralytics import YOLO

model = YOLO("yolov8s.pt")   # pretrained
results = model.predict(r"C:\WESEE\Ships\Pakistan\pakistan_submarine\Mid Jet\images", save_txt=True)

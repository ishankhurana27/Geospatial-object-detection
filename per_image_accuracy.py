import os
import yaml
import pandas as pd
from ultralytics import YOLO
from pathlib import Path
import numpy as np

def load_val_images_labels(data_yaml):
    """Load validation images and their corresponding label paths from YOLO data.yaml"""
    with open(data_yaml) as f:
        data = yaml.safe_load(f)

    val_images = data.get("val")
    if not val_images:
        raise ValueError("Validation images path not found in data.yaml")

    if isinstance(val_images, list):
        image_paths = val_images
    else:
        image_paths = list(Path(val_images).rglob("*.[jp][pn]g"))  # jpg or png

    return image_paths

def load_labels_for_image(image_path):
    """Load YOLO format labels for an image"""
    label_path = Path(image_path).with_suffix(".txt").parent.parent / "labels" / "val" / Path(image_path).with_suffix(".txt").name
    gt_class_ids = []
    if label_path.exists():
        with open(label_path, "r") as f:
            for line in f.readlines():
                cls_id = int(line.split()[0])
                gt_class_ids.append(cls_id)
    return gt_class_ids

def calculate_accuracy(pred_cls_ids, gt_cls_ids):
    """Simple per-image accuracy: #correct detections / total ground truth objects"""
    if not gt_cls_ids:
        return 0.0
    correct = sum([1 for cls in pred_cls_ids if cls in gt_cls_ids])
    return round(correct / len(gt_cls_ids), 2)

def evaluate_and_save_excel():
    # Load model
    model = YOLO(r"C:\WESEE\Ships\runs\detect\ships_yolo11n\weights\best.pt")
    
    # Load validation images
    data_yaml = r"C:\WESEE\Ships\main\data.yaml"
    val_images = load_val_images_labels(data_yaml)

    results_list = []

    for img_path in val_images:
        # Get predictions
        results = model.predict(source=str(img_path), imgsz=640, conf=0.25, verbose=False)
        r = results[0]  # Single image result

        boxes = r.boxes
        num_detections = len(boxes)
        confs = boxes.conf.cpu().numpy() if boxes.conf is not None else []
        cls_ids = boxes.cls.cpu().numpy() if boxes.cls is not None else []

        # Load ground truth labels
        gt_cls_ids = load_labels_for_image(img_path)

        # Calculate accuracy
        accuracy = calculate_accuracy(cls_ids.tolist(), gt_cls_ids)

        results_list.append({
            "image": str(img_path),
            "num_detections": num_detections,
            "confidences": ", ".join([f"{c:.2f}" for c in confs.tolist()]),
            "class_ids": ", ".join([str(int(c)) for c in cls_ids.tolist()]),
            "accuracy": accuracy
        })

        print(f"Processed: {img_path} | Detections: {num_detections} | Accuracy: {accuracy}")

    # Save to Excel
    df = pd.DataFrame(results_list)
    save_dir = Path("runs/detect/per_image_results_excel")
    save_dir.mkdir(parents=True, exist_ok=True)
    save_file = save_dir / "per_image_results_with_accuracy.xlsx"
    df.to_excel(save_file, index=False)
    
    print(f"\nPer-image results with accuracy saved to Excel: {save_file}")

if __name__ == "__main__":
    evaluate_and_save_excel()

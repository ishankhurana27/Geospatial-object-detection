from ultralytics import YOLO

def evaluate():
    # Load your trained model
    model = YOLO(r"D:\Downloads New\Clg Project\App\runs\detect\ships_yolo11n\weights\best.pt")

    # Run validation
    results = model.val(
        data=r"D:\Downloads New\Clg Project\App\Dataset\data.yaml",
        imgsz=640,
        split="val"
    )

    # Extract metrics
    metrics = results.results_dict

    print("\n📊 YOLOv8n Evaluation Metrics:")
    print(f"Precision    : {metrics['metrics/precision(B)']:.4f}")
    print(f"Recall       : {metrics['metrics/recall(B)']:.4f}")
    print(f"mAP@0.5      : {metrics['metrics/mAP50(B)']:.4f}")
    print(f"mAP@0.5:0.95 : {metrics['metrics/mAP50-95(B)']:.4f}")

    # Compute F1 score
    precision = metrics['metrics/precision(B)']
    recall = metrics['metrics/recall(B)']
    f1 = 2 * (precision * recall) / (precision + recall + 1e-6)
    print(f"F1 Score     : {f1:.4f}")


if __name__ == "__main__":
    evaluate()

import cv2
import os

# Paths
image_path = r"D:\Downloads New\Clg Project\App\Dataset\images\train\Airborne early warning control Aircraft1.jpg"
label_path = r"D:\Downloads New\Clg Project\App\Dataset\labels\train\Airborne early warning control Aircraft1.txt"

# ✅ Define your actual classes (update according to your dataset)
class_names = ["ship", "submarine", "boat", "yacht", "tanker"]

# Load image
img = cv2.imread(image_path)
h, w, _ = img.shape

# Read YOLO labels
with open(label_path, "r") as f:
    for line in f.readlines():
        cls, x_center, y_center, bw, bh = map(float, line.split())
        cls = int(cls)

        # Convert YOLO format (relative) to pixel coordinates
        x_center *= w
        y_center *= h
        bw *= w
        bh *= h

        x1 = int(x_center - bw / 2)
        y1 = int(y_center - bh / 2)
        x2 = int(x_center + bw / 2)
        y2 = int(y_center + bh / 2)

        # Draw bounding box
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)

        # ✅ Safe class name lookup (avoids index errors)
        label = class_names[cls] if cls < len(class_names) else f"class_{cls}"
        cv2.putText(img, label, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

# Show image
cv2.imshow("YOLO Labels", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

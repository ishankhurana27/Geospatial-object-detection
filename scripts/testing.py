from ultralytics import YOLO
import cv2
import os

# ===== Load your trained YOLOv8 model =====
model_path = r"C:\WESEE\Ships\runs\detect\ships_yolo11n\weights\best.pt"
model = YOLO(model_path)

# ===== Path to the image to test =====

image_path = r"C:\WESEE\Ships\China\chinaaircraft\ASW & Maritime Patrol\images\China ASW & Maritime Patrol Aircraft 1.jpg"

# ===== Predict with bounding boxes =====
results = model.predict(
    source=image_path,
    conf=0.25,      # minimum confidence to show
    save=False,     # we'll show manually
    show=False      # don't auto-open
)

# ===== Annotate the image manually =====
for result in results:
    annotated_frame = result.plot()
    # draws boxes + labels

# Display using OpenCV
cv2.imshow("YOLOv8 Prediction", annotated_frame)
cv2.waitKey(0)
cv2.destroyAllWindows()

# ===== Optional: save the annotated image =====
cv2.imwrite("annotated_img1.jpg", annotated_frame)

# Save
save_path = os.path.join(
    os.path.dirname(image_path), 
    "china_navy_collage_annotated.jpg"
)
cv2.imwrite(save_path, annotated_frame)
print(f"Annotated image saved at: {save_path}")
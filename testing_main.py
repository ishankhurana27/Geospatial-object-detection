from   ultralytics import YOLO
import cv2
import os
import shutil


output_folder = r"D:\Downloads New\Clg Project\App\annotation"

# Clear the folder before saving new results
if os.path.exists(output_folder):
    shutil.rmtree(output_folder)   # removes the whole folder with old files
os.makedirs(output_folder)         # create fresh empty folder


# ===== Load your trained YOLOv8 model =====
model_path = r"D:\Downloads New\Clg Project\App\runs\detect\ships_yolo11n\weights\best.pt"
model = YOLO(model_path)

# ===== Path to the image to test =====
image_path = r"D:\Downloads New\Clg Project\App\Dataset\images\train\Airborne early warning control Aircraft1.jpg"

# ===== Folder where you want to save annotated results =====


# ===== Predict with bounding boxes =====
results = model.predict(
    source=image_path,
    conf=0.25,   # minimum confidence
    save=False,  # don't auto save by YOLO
    show=False   # don't auto show
)

# ===== Annotate the image manually =====
for result in results:
    annotated_frame = result.plot()  # draws boxes + labels

    # Display using OpenCV
    #cv2.imshow("YOLOv8 Prediction", annotated_frame)
    #cv2.waitKey(0)
    #cv2.destroyAllWindows()

    # ===== Save annotated image in the clean folder =====
    file_name = "annotated_result.jpg"  # you can make this dynamic if needed
    save_path = os.path.join(output_folder, file_name)
    cv2.imwrite(save_path, annotated_frame)

    print(f"✅ Annotated image saved at: {save_path}")

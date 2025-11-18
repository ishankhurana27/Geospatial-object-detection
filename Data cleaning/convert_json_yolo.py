import os
import json

# Folder paths
json_folder = r"C:\WESEE\Ships\main\labels\train\aircraft"
yolo_folder = r"C:\WESEE\Ships\text"

# Create YOLO folder if it doesn't exist
os.makedirs(yolo_folder, exist_ok=True)

# Label mapping
label_map = {
    "China AEW&C Aircraft" : 28,
    "China ASW & Maritime Patrol Aircraft" : 29,
    "China Attack Aircraft" : 30,
    "China Bombers Aircraft" : 31,
    "China Fighters Aircraft" : 32,
    "China Fighters Trainer Aircraft" : 33,
    "China Helicopters Aircraft" :  34,
    "China Recon Fighters Aircraft" : 35,
    "China Recon UAVs Aircraft" : 36,
    "China Trainer Aircraft" : 37,
    "China Transport Aircraft" : 38,
}


def convert_to_yolo(points, img_width, img_height):
    x_coords = [p[0] for p in points]
    y_coords = [p[1] for p in points]
    
    x_min = min(x_coords)
    x_max = max(x_coords)
    y_min = min(y_coords)
    y_max = max(y_coords)
    
    # YOLO format
    x_center = ((x_min + x_max) / 2) / img_width
    y_center = ((y_min + y_max) / 2) / img_height
    width = (x_max - x_min) / img_width
    height = (y_max - y_min) / img_height
    
    return x_center, y_center, width, height

# Process each JSON file
for file_name in os.listdir(json_folder):
    if file_name.endswith(".json"):
        json_path = os.path.join(json_folder, file_name)
        with open(json_path, "r") as f:
            data = json.load(f)
        
        # Image size
        img_width = data.get("imageWidth") or 1
        img_height = data.get("imageHeight") or 1
        
        yolo_lines = []
        for shape in data["shapes"]:
            label = shape["label"]
            points = shape["points"]
            if label in label_map:
                class_id = label_map[label]
                x_center, y_center, width, height = convert_to_yolo(points, img_width, img_height)
                yolo_lines.append(f"{class_id} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}")
        
        # Save YOLO txt
        txt_name = file_name.replace(".json", ".txt")
        txt_path = os.path.join(yolo_folder, txt_name)
        with open(txt_path, "w") as f:
            f.write("\n".join(yolo_lines))

print("Conversion complete!")

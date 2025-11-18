import os
import shutil

# Source folder containing mixed files
source_dir = r"C:\WESEE\Ships\China\chinaaircraft\Transport"

# Destination folders
images_dir = os.path.join(source_dir, "images")
json_dir = os.path.join(source_dir, "json")

# Create folders if they don't exist
os.makedirs(images_dir, exist_ok=True)
os.makedirs(json_dir, exist_ok=True)

# Move files to respective folders
for filename in os.listdir(source_dir):
    filepath = os.path.join(source_dir, filename)
    if os.path.isfile(filepath):
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            shutil.move(filepath, os.path.join(images_dir, filename))
        elif filename.lower().endswith(".json"):
            shutil.move(filepath, os.path.join(json_dir, filename))

print("Files organized successfully!")

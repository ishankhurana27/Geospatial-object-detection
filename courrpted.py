from PIL import Image
import os

# Folder containing images
image_dir = r"C:\WESEE\Ships\main\images"  # Change this to your images folder

corrupt_images = []

for filename in os.listdir(image_dir):
    if filename.lower().endswith((".jpg", ".jpeg", ".png")):
        path = os.path.join(image_dir, filename)
        try:
            img = Image.open(path)
            img.verify()  # Verify checks for corruption
        except Exception as e:
            corrupt_images.append(filename)
            print(f"Corrupt image: {filename}, Error: {e}")

print(f"\nTotal corrupted images found: {len(corrupt_images)}")

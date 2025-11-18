import os

# Path to the folder containing your images
folder_path = r"C:\WESEE\Ships\China\chinaaircraft\Transport"   # change to your folder

# Get list of image files
files = os.listdir(folder_path)

# Sort files to rename in order (optional)
files.sort()

# Rename first 50 images
for i, filename in enumerate(files[:150], start=1):
    # Get file extension (like .jpg, .png, etc.)
    ext = os.path.splitext(filename)[1]
    # New filename
    new_name = f"China Transport Aircraft {i}{ext}"
    # Full path
    
    src = os.path.join(folder_path, filename)
    dst = os.path.join(folder_path, new_name)
    os.rename(src, dst)
    print(f"Renamed: {filename} -> {new_name}")

print("✅ Renaming completed!")

import os

def check_image_label_pairs(images_dir, labels_dir, img_ext=".jpg", label_ext=".txt"):
    """
    Check if each image has a corresponding TXT label file and vice versa.

    Args:
        images_dir (str): Path to images folder
        labels_dir (str): Path to labels folder
        img_ext (str): Extension of image files (default: .jpg)
        label_ext (str): Extension of label files (default: .txt)
    """

    # Collect image basenames
    image_files = [f for f in os.listdir(images_dir) if f.lower().endswith(img_ext)]
    image_basenames = {os.path.splitext(f)[0] for f in image_files}

    # Collect txt basenames
    label_files = [f for f in os.listdir(labels_dir) if f.lower().endswith(label_ext)]
    label_basenames = {os.path.splitext(f)[0] for f in label_files}

    # Check images without labels
    missing_labels = image_basenames - label_basenames
    if missing_labels:
        print("⚠️ Images without TXT labels:")
        for name in sorted(missing_labels):
            print(f"  {name}{img_ext}")
    else:
        print("✅ All images have TXT labels")

    # Check labels without images
    missing_images = label_basenames - image_basenames
    if missing_images:
        print("⚠️ TXT labels without images:")
        for name in sorted(missing_images):
            print(f"  {name}{label_ext}")
    else:
        print("✅ All TXT labels have images")

    # Dataset summary
    print("\n📊 Dataset Summary:")
    print(f"Total images: {len(image_files)}")
    print(f"Total TXT labels: {len(label_files)}")
    print(f"Valid pairs: {len(image_basenames & label_basenames)}")


if __name__ == "__main__":
    images_dir = r"C:\WESEE\Ships\main\images\val"
    labels_dir = r"C:\WESEE\Ships\main\labels\val"
    check_image_label_pairs(images_dir, labels_dir)

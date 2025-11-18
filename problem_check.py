import os

labels_dir = r"C:\WESEE\Ships\main\labels\val"  # root labels directory
valid_classes = 24  # dataset.yaml says classes are 0–23

def check_labels(labels_dir, valid_classes):
    invalid_files = []
    for root, _, files in os.walk(labels_dir):
        for file in files:
            if file.endswith(".txt"):
                path = os.path.join(root, file)
                with open(path, "r") as f:
                    for i, line in enumerate(f, 1):
                        parts = line.strip().split()
                        if not parts:
                            continue
                        try:
                            cls = int(parts[0])
                            if cls >= valid_classes:
                                invalid_files.append((path, i, cls))
                        except ValueError:
                            print(f"⚠ Invalid format in {path} line {i}: {line.strip()}")
    if invalid_files:
        print("\n❌ Found invalid class IDs:")
        for path, line_num, cls in invalid_files:
            print(f"File: {path} | Line {line_num} | Invalid class: {cls}")
    else:
        print("✅ No invalid class IDs found. All labels are within 0–23.")

check_labels(labels_dir, valid_classes)

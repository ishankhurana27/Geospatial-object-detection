import os
import json

# Folder containing JSON files
json_dir = r"C:\WESEE\Ships\China\chinaaircraft\json"

# Dictionary to store label → list of files
label_to_files = {}

# Loop through all JSON files
for filename in os.listdir(json_dir):
    if filename.lower().endswith(".json"):
        filepath = os.path.join(json_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Collect all labels in this JSON file
            labels_in_file = set()
            for shape in data.get("shapes", []):
                label = shape.get("label")
                if label:
                    labels_in_file.add(label)

            # Add file to each label in the dictionary
            for label in labels_in_file:
                if label not in label_to_files:
                    label_to_files[label] = []
                label_to_files[label].append(filename)

# Display results
for label, files in label_to_files.items():
    print(f"\nLabel: {label}")
    for f in files:
        print(f"  {f}")

print(f"\n✅ Total distinct labels: {len(label_to_files)}")

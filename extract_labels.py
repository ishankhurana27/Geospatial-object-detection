import os
import json

# Folder containing JSON files
json_dir = r"C:\WESEE\Ships\China\chinaaircraft\json"

# Set to store distinct labels
distinct_labels = set()

# Loop through all JSON files
for filename in os.listdir(json_dir):
    if filename.lower().endswith(".json"):
        filepath = os.path.join(json_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            for shape in data.get("shapes", []):
                label = shape.get("label")
                if label:
                    distinct_labels.add(label)

# Print all distinct labels
print("✅ Distinct Labels Found:")
for label in sorted(distinct_labels):
    print(label)

print(f"\nTotal distinct labels: {len(distinct_labels)}")

import os
import json

# Folder containing JSON files
json_dir = r"C:\WESEE\Ships\China\chinaaircraft\json\chng"

# New label you want to set
new_label = "China Helicopters Aircraft"

# Loop through all JSON files
for filename in os.listdir(json_dir):
    if filename.lower().endswith(".json"):
        filepath = os.path.join(json_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Update all shapes to the new label
        for shape in data.get("shapes", []):
            shape["label"] = new_label

        # Save back to the same file
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

print(f"✅ All JSON labels updated to '{new_label}'")

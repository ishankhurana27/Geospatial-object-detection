import os
import json

# Folder containing JSON files
json_dir = r"C:\WESEE\Ships\China\chinaaircraft\json"

# Loop through all JSON files
for filename in os.listdir(json_dir):
    if filename.lower().endswith(".json"):
        filepath = os.path.join(json_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Check if any shape has label "4"
            for shape in data.get("shapes", []):
                if shape.get("label") == "4":
                    print(f"File '{filename}' contains label '4'")
                    break  # No need to check further shapes in this file

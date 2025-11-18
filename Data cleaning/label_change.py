import os
import json

# Directory containing JSON files
input_dir = "C:\WESEE\Ships\China\chinasubmarine\Conventional ballistic missile submarines\json"
output_dir = "updated_json"

# Create output folder if not exists
os.makedirs(output_dir, exist_ok=True)

# Loop through all JSON files in the directory
for filename in os.listdir(input_dir):
    if filename.endswith(".json"):
        input_path = os.path.join(input_dir, filename)
        output_path = os.path.join(output_dir, filename)

        # Load JSON
        with open(input_path, "r") as f:
            data = json.load(f)

        # Update labels
        for shape in data.get("shapes", []):
            if shape.get("label") == "Conventional Ballistic Missile Submarines":
                shape["label"] = "China Conventional Ballistic Missile Submarines"

        # Save updated JSON
        with open(output_path, "w") as f:
            json.dump(data, f, indent=2)

        print(f"Updated: {filename}")

print("✅ All JSON files updated and saved in 'updated_json' folder")

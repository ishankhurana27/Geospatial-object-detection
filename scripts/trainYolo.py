from ultralytics import YOLO
import os
import argparse

# ======== Settings ========
dataset_path = r"D:\Downloads New\Clg Project\App\Dataset"
data_yaml = os.path.join(dataset_path, "data.yaml")

# full classes list (39)
classes = [
    "Pakistan Auxilliary Feet",
    "Pakistan Corvettes ship",
    "Pakistan Fast Patrol Craft",
    "Pakistan Frigates",
    "Pakistan Mine Counter Measure vessels",
    "Pakistan Conventional Power Attacker Submarine",
    "Pakistan Hangor Submarine",
    "Pakistan Mid Jet Submarine",
    "Pakistan Airborne early warning control Aircraft",
    "Pakistan Combatt Aircraft",
    "Pakistan Electronic Warfare Aircraft",
    "Pakistan Trainer Aircraft",
    "Pakistan Transport Aircraft",
    "China Aircraft Carriers Ships",
    "China Amphibious Assault Ship",
    "China Amphibious Transport Ships",
    "China Auxillarie Ships",
    "China Corvettes Ships",
    "China Destroyers Ships",
    "China Frigates Ships",
    "China Gunboats Ships",
    "China Landing Ships",
    "China Mine Warfare Ships",
    "China Missile Boats Ships",
    "China Nuclear Ballistic Missile Submarines",
    "China Conventional Attack Submarines",
    "China Conventional Ballistic Missile Submarines",
    "China Nuclear Attack Submarines",
    "China AEW&C Aircraft",
    "China ASW & Maritime Patrol Aircraft",
    "China Attack Aircraft",
    "China Bombers Aircraft",
    "China Fighters Aircraft",
    "China Fighters Trainer Aircraft",
    "China Helicopters Aircraft",
    "China Recon Fighters Aircraft",
    "China Recon UAVs Aircraft",
    "China Trainer Aircraft",
    "China Transport Aircraft"
]

def make_data_yaml(path, dataset_root):
    """Create a minimal data.yaml pointing to images/train and images/val."""
    train_images = os.path.join(dataset_root, "images", "train")
    val_images = os.path.join(dataset_root, "images", "val")

    # Use forward slashes in YAML (works fine on Windows)
    train_images = train_images.replace("\\", "/")
    val_images = val_images.replace("\\", "/")

    nc = len(classes)
    names_list = "[" + ", ".join(f"'{c}'" for c in classes) + "]"

    content = (
        f"train: {train_images}\n"
        f"val:   {val_images}\n"
        f"nc: {nc}\n"
        f"names: {names_list}\n"
    )

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ data.yaml created at {path}")
    print("Contents:")
    print(content)

def ensure_data_yaml(path, dataset_root, force=False):
    """Ensure data.yaml exists. Do NOT overwrite unless force=True."""
    if os.path.exists(path) and not force:
        print(f"data.yaml already exists at: {path}  (will NOT overwrite)")
        return
    make_data_yaml(path, dataset_root)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true", help="Force recreate data.yaml (overwrites existing).")
    args = parser.parse_args()

    # Ensure data.yaml exists (unless it already exists and --force not passed)
    ensure_data_yaml(data_yaml, dataset_path, force=args.force)

    # ======== 3. Train and predict ========
    # Load model (make sure checkpoint exists - replace if needed)
    model = YOLO("yolo11n.pt")

    # Recommended defaults for a ~6GB GPU: smaller batch (8 or 4)
    results = model.train(
        data=data_yaml,
        epochs=50,
        imgsz=640,
        batch=8,                # reduce to 4 or 2 if OOM
        name="ships_yolo11n",
        device="cuda:0",        # use GPU
        workers=2,
        patience=10
    )

    # Evaluate / Predict
    test_images = os.path.join(dataset_path, "images", "val")
    predictions = model.predict(source=test_images, save=True)

    print("🚀 Training and prediction with GPU completed!")

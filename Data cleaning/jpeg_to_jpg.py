import os

folder = r"C:\WESEE\Ships\Pakistan\pakistan_ships\main\images\train_submarine"

for filename in os.listdir(folder):
    if filename.endswith(".jpeg"):
        base = os.path.splitext(filename)[0]
        new_name = base + ".jpg"
        os.rename(os.path.join(folder, filename), os.path.join(folder, new_name))

print("All .jpeg files converted to .jpg")

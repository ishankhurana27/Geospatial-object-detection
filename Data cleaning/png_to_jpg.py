import os

directory = r"C:\WESEE\Ships\China\china\china_ships\Aircraft_carriers"

for filename in os.listdir(directory):
    if filename.lower().endswith((".png", ".jpg", ".jpeg")):
        src = os.path.join(directory, filename)

        base, ext = os.path.splitext(filename)
        new_name = f"China Aircraft Carrier {base.split()[-1]}{ext}"  # your logic
        dst = os.path.join(directory, new_name)

        counter = 1
        while os.path.exists(dst):  # if already exists, add suffix
            new_name = f"{base}_{counter}{ext}"
            dst = os.path.join(directory, new_name)
            counter += 1

        os.rename(src, dst)
        print(f"✅ Renamed: {filename} -> {new_name}")

import os

def remove_png_files(directory):
    for filename in os.listdir(directory):
        if filename.lower().endswith(".png"):
            file_path = os.path.join(directory, filename)
            try:
                os.remove(file_path)
                print(f"🗑️ Deleted: {filename}")
            except Exception as e:
                print(f"❌ Error deleting {filename}: {e}")

if __name__ == "__main__":
    directory = r"C:\WESEE\Ships\China\china\china_ships\Amphibious_assault_ships\Type076_Yulan"  # change this
    remove_png_files(directory)

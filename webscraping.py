import os
import requests
from bs4 import BeautifulSoup
from PIL import Image

#  ** CONFIGURATION **

# Example 1: Container Ships
#URL = "https://en.wikipedia.org/wiki/List_of_largest_container_ships"
#prefix = "container"
#
## Example 2: Tankers
#URL = "https://en.wikipedia.org/wiki/List_of_tankers"
#prefix = "tanker"

# Example 3: Pakistan Navy Ships
URL = "https://commons.wikimedia.org/wiki/Category%3APNS_Saif_%28253%29_Frigate"
prefix = "Frigates"

IMAGE_FOLDER = "C:\WESEE\Ships\Pakistan\Frigates/" #folder for downloaded images
os.makedirs(IMAGE_FOLDER, exist_ok=True)

def download_images():
    print(f"Fetching images from: {URL}")
    resp = requests.get(URL, timeout=10)
    soup = BeautifulSoup(resp.text, "html.parser")

    # Look inside all wikitable tables, and also within the content
    tables = soup.find_all("table", {"class": "wikitable"})
    downloaded = []
    count = 0

    for table in tables:
        # Inside each table row
        for row in table.find_all("tr"):
            img = row.find("img")
            if not img:
                continue

            src = img.get("src")
            if not src:
                continue
            if src.startswith("//"):
                src = "https:" + src
            elif src.startswith("/"):
                src = "https://en.wikipedia.org" + src

            # Skip flags, logos, icons
            low_src = src.lower()
            skip_keywords = ["flag", "logo", "icon", "medal", "emblem"]
            if any(kw in low_src for kw in skip_keywords):
                continue

            # Save the image
            try:
                img_data = requests.get(src, timeout=10).content
                fname = f"{prefix}_{count}.jpg"
                fpath = os.path.join(IMAGE_FOLDER, fname)
                with open(fpath, "wb") as f:
                    f.write(img_data)
                downloaded.append(fpath)
                print(f"  Downloaded: {fname}")
                count += 1
            except Exception as ex:
                print(f"  Error downloading {src}: {ex}")

    return downloaded

def analyze_images():
    print("\nAnalyzing downloaded images:")
    for filename in os.listdir(IMAGE_FOLDER):
        path = os.path.join(IMAGE_FOLDER, filename)
        try:
            with Image.open(path) as img:
                w, h = img.size
                size_kb = round(os.path.getsize(path) / 1024, 2)
                print({
                    "Filename": filename,
                    "Format": img.format,
                    "SizeKB": size_kb,
                    "Width": w,
                    "Height": h
                })
        except Exception as e:
            print(f"  Cannot analyze {filename}: {e}")

_name_ = "_main_"
if _name_ == "_main_":
    print("Starting image download + analysis...")
    downloaded = download_images()
    if not downloaded:
        print("No images found or downloaded.")
    else:
        analyze_images()
    print("\nDone!")
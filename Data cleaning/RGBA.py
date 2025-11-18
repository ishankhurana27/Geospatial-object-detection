from PIL import Image

# Open image
img = Image.open(r"C:\WESEE\Ships\Pakistan\pakistan_aircraft\Trainer\Trainer Aircraft 14.jpg")

# Convert to RGB if it has an alpha channel
if img.mode == "RGBA":
    img = img.convert("RGB")

# Save as JPEG
img.save("output.jpg", "JPEG")

# # # # import os

# # # # def check_image_json_pairs(images_dir, labels_dir, img_ext=".jpg", label_ext=".json"):
# # # #     """
# # # #     Check if each image has a corresponding JSON label file and vice versa.

# # # #     Args:
# # # #         images_dir (str): Path to images folder
# # # #         labels_dir (str): Path to labels folder
# # # #         img_ext (str): Extension of image files
# # # #         label_ext (str): Extension of label files
# # # #     """

# # # #     # Collect image basenames
# # # #     image_files = [f for f in os.listdir(images_dir) if f.lower().endswith(img_ext)]
# # # #     image_basenames = {os.path.splitext(f)[0] for f in image_files}

# # # #     # Collect json basenames
# # # #     label_files = [f for f in os.listdir(labels_dir) if f.lower().endswith(label_ext)]
# # # #     label_basenames = {os.path.splitext(f)[0] for f in label_files}

# # # #     # Check images without JSON
# # # #     missing_labels = image_basenames - label_basenames
# # # #     if missing_labels:
# # # #         print("⚠️ Images without JSON labels:")
# # # #         for name in sorted(missing_labels):
# # # #             print(f"  {name}{img_ext}")
# # # #     else:
# # # #         print("✅ All images have JSON labels")

# # # #     # Check JSON without images
# # # #     missing_images = label_basenames - image_basenames
# # # #     if missing_images:
# # # #         print("⚠️ JSON labels without images:")
# # # #         for name in sorted(missing_images):
# # # #             print(f"  {name}{label_ext}")
# # # #     else:
# # # #         print("✅ All JSON labels have images")

# # # #     # Dataset summary
# # # #     print("\n📊 Dataset Summary:")
# # # #     print(f"Total images: {len(image_files)}")
# # # #     print(f"Total JSON labels: {len(label_files)}")
# # # #     print(f"Valid pairs: {len(image_basenames & label_basenames)}")


# # # # if __name__ == "__main__":
# # # #     images_dir = r"C:\WESEE\Ships\China\chinaaircraft\images"
# # # #     labels_dir = r"C:\WESEE\Ships\China\chinaaircraft\json"
# # # #     check_image_json_pairs(images_dir, labels_dir)



# # # import os

# # # def find_extra_file(images_dir, labels_dir, img_ext=".jpg", label_ext=".json"):
# # #     # Collect image basenames
# # #     image_files = [f for f in os.listdir(images_dir) if f.lower().endswith(img_ext)]
# # #     image_basenames = {os.path.splitext(f)[0].strip() for f in image_files}

# # #     # Collect json basenames
# # #     label_files = [f for f in os.listdir(labels_dir) if f.lower().endswith(label_ext)]
# # #     label_basenames = {os.path.splitext(f)[0].strip() for f in label_files}

# # #     print(f"🔎 Total images found ({img_ext}): {len(image_files)}")
# # #     print(f"🔎 Total JSON found ({label_ext}): {len(label_files)}")

# # #     # Extra JSON (present in labels but not in images)
# # #     extra_json = label_basenames - image_basenames
# # #     print(f"⚠️ Extra JSON count: {len(extra_json)}")
# # #     for name in sorted(extra_json):
# # #         print(f"   {name}{label_ext}")

# # #     # Extra Images (present in images but not in labels)
# # #     extra_images = image_basenames - label_basenames
# # #     print(f"⚠️ Extra Images count: {len(extra_images)}")
# # #     for name in sorted(extra_images):
# # #         print(f"   {name}{img_ext}")

# # # if __name__ == "__main__":
# # #     images_dir = r"C:\WESEE\Ships\China\chinaaircraft\images"
# # #     labels_dir = r"C:\WESEE\Ships\China\chinaaircraft\json"
# # #     find_extra_file(images_dir, labels_dir)

# # import os

# # def count_all_items(folder_path):
# #     all_items = os.listdir(folder_path)
# #     print(f"📂 Total items in '{folder_path}': {len(all_items)}")

# # if __name__ == "__main__":
# #     folder_path = r"C:\WESEE\Ships\China\chinaaircraft\json"
# #     count_all_items(folder_path)


# import os

# def list_distinct_items(folder_path):
#     # Get all items
#     all_items = os.listdir(folder_path)

#     # Separate into files and folders
#     files = [f for f in all_items if os.path.isfile(os.path.join(folder_path, f))]
#     folders = [f for f in all_items if os.path.isdir(os.path.join(folder_path, f))]

#     # Get distinct extensions
#     extensions = {os.path.splitext(f)[1].lower() for f in files}

#     print(f"📂 Folder: {folder_path}")
#     print(f"📊 Total items: {len(all_items)}")
#     print(f"📁 Subfolders: {len(folders)}")
#     print(f"📄 Files: {len(files)}\n")

#     print("📌 Distinct file extensions:")
#     if extensions:
#         for ext in sorted(extensions):
#             print(f"   {ext if ext else '[No Extension]'}")
#     else:
#         print("   None")

# if __name__ == "__main__":
#     folder_path = r"C:\WESEE\Ships\China\chinaaircraft\json"
#     list_distinct_items(folder_path)


import os

def list_jpg_in_json_folder(folder_path):
    jpg_files = [f for f in os.listdir(folder_path) if f.lower().endswith(".jpg")]
    
    if jpg_files:
        print("📸 JPG files found inside the JSON folder:")
        for f in jpg_files:
            print(f)
    else:
        print("✅ No JPG files found inside the JSON folder.")

if __name__ == "__main__":
    folder_path = r"C:\WESEE\Ships\China\chinaaircraft\json"
    list_jpg_in_json_folder(folder_path)

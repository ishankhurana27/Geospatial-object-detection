import os

def find_empty_txt_files(folder_path):
    # Get list of all txt files in the folder
    txt_files = [f for f in os.listdir(folder_path) if f.endswith(".txt")]

    empty_files = []

    for file_name in txt_files:
        file_path = os.path.join(folder_path, file_name)
        
        # Check if file is empty
        if os.path.getsize(file_path) == 0:
            empty_files.append(file_name)

    return empty_files

if __name__ == "__main__":
    folder_path = r"C:\WESEE\Ships\text"  # Change this to your folder path
    empty_files = find_empty_txt_files(folder_path)

    if empty_files:
        print("Empty text files found:")
        for file in empty_files:
            print(file)
    else:
        print("No empty text files found.")

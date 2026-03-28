import os
import shutil

# Folder path (change this to your folder)
path = input("Enter folder path: ")

# File type categories
types = {
    "Images": [".jpg", ".png", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Others": []
}

# Create folders if not exist
for folder in types:
    folder_path = os.path.join(path, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

# Move files
for file in os.listdir(path):
    file_path = os.path.join(path, file)

    if os.path.isfile(file_path):
        moved = False
        for folder, extensions in types.items():
            if any(file.lower().endswith(ext) for ext in extensions):
                shutil.move(file_path, os.path.join(path, folder, file))
                moved = True
                break
        
        if not moved:
            shutil.move(file_path, os.path.join(path, "Others", file))

print("✅ Files Organized Successfully!")
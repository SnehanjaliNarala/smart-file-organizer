import os
import shutil
from utils import get_category, create_folder

def organize_files(path):
    if not os.path.exists(path):
        print("❌ Invalid folder path")
        return

    files = os.listdir(path)
    summary = {}

    for file in files:
        file_path = os.path.join(path, file)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        category = get_category(file)
        destination_folder = create_folder(path, category)

        destination_path = os.path.join(destination_folder, file)

        # Handle duplicate files
        count = 1
        base, ext = os.path.splitext(file)

        while os.path.exists(destination_path):
            new_name = f"{base}_{count}{ext}"
            destination_path = os.path.join(destination_folder, new_name)
            count += 1

        shutil.move(file_path, destination_path)

        summary[category] = summary.get(category, 0) + 1

    print("\n✅ Files Organized Successfully!\n")
    print("📊 Summary:")
    for key, value in summary.items():
        print(f"{key}: {value} files")
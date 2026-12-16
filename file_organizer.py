import os
import shutil

def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print("Folder does not exist!")
        return

    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".docx", ".txt", ".doc"],
        "Videos": [".mp4", ".mkv", ".avi"],
        "Music": [".mp3", ".wav"],
        "Others": []
    }

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        if os.path.isfile(file_path):
            extension = os.path.splitext(file_name)[1].lower()

            category = "Others"

            for folder, extensions in file_types.items():
                if extension in extensions:
                    category = folder
                    break

            target_folder = os.path.join(folder_path, category)
            os.makedirs(target_folder, exist_ok=True)

            destination = os.path.join(target_folder, file_name)

            if not os.path.exists(destination):
                shutil.move(file_path, destination)
                print(f"Moved {file_name} to {category}")

    print("\nFile organization completed successfully!")


folder_path = input("Enter folder path to organize: ")
organize_files(folder_path)
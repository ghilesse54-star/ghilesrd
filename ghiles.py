
import os
import shutil

def organize_files(folder):
    if not os.path.isdir(folder):
        print("Folder not found!")
        return

    categories = {
        "Images": [".png", ".jpg", ".jpeg", ".gif"],
        "Videos": [".mp4", ".mkv", ".avi"],
        "Documents": [".pdf", ".docx", ".txt"],
        "Music": [".mp3", ".wav"],
        "Archives": [".zip", ".rar"]
    }

    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)

        if os.path.isfile(path):
            extension = os.path.splitext(filename)[1].lower()

            for category, extensions in categories.items():
                if extension in extensions:
                    destination = os.path.join(folder, category)
                    os.makedirs(destination, exist_ok=True)

                    new_path = os.path.join(destination, filename)

                    if not os.path.exists(new_path):
                        shutil.move(path, new_path)

                    break

    print("Files organized successfully!")

if __name__ == "__main__":
    folder = input("Enter folder path: ")
    organize_files(folder)

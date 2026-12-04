
from pathlib import Path


SUPPORTED_EXTENSIONS = {
    ".pdf", ".doc", ".docx", ".xls", ".xlsx",
    ".ppt", ".pptx", ".txt", ".csv",
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"
}


def scan_folder(folder_path):
    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("Folder does not exist.")
        return []

    new_files = []

    for path in folder.iterdir():
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            new_files.append(path)

    return new_files


def display_folder_files(folder_path):
    files = scan_folder(folder_path)

    if not files:
        print("No supported documents found.")
        return

    print("\n========== FOLDER SCAN ==========")

    for file in files:
        print(file.name)

    print(f"\nTotal documents found: {len(files)}")
    print("================================")


if __name__ == "__main__":
    print("Folder Monitor is ready!")
    print("Use scan_folder(folder_path) to scan a folder.")

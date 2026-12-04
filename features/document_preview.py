
from pathlib import Path


def preview_document(file_path):
    path = Path(file_path)

    if not path.exists() or not path.is_file():
        print("Document not found.")
        return False

    extension = path.suffix.lower()

    print("\n========== DOCUMENT PREVIEW ==========")
    print(f"Name: {path.name}")
    print(f"Type: {extension}")
    print(f"Size: {path.stat().st_size} bytes")

    if extension in [".txt", ".csv"]:
        try:
            with path.open("r", encoding="utf-8", errors="replace") as file:
                print("\nContent preview:")
                print(file.read(2000))
        except OSError as error:
            print(f"Could not read file: {error}")

    elif extension in [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"]:
        print("Image file detected.")
        print("Image preview will be available in the graphical interface.")

    elif extension == ".pdf":
        print("PDF detected. PDF preview will be added using PyMuPDF.")

    else:
        print("Preview is not yet supported for this format.")

    print("======================================")
    return True


if __name__ == "__main__":
    print("Document Preview module is ready!")


from pathlib import Path


def preview_rename(file_path, new_name):
    original = Path(file_path)

    if not original.exists() or not original.is_file():
        print("File not found.")
        return None

    new_name = new_name.strip()

    if not new_name:
        print("New filename cannot be empty.")
        return None

    if Path(new_name).name != new_name or new_name in {".", ".."}:
        print("Enter a filename only, without folder paths.")
        return None

    if not Path(new_name).suffix:
        new_name += original.suffix

    destination = original.with_name(new_name)

    if destination.exists():
        print("A file with that name already exists.")
        return None

    return destination


def rename_document(file_path, new_name):
    destination = preview_rename(file_path, new_name)

    if destination is None:
        return False

    print(f"Old name: {Path(file_path).name}")
    print(f"New name: {destination.name}")

    confirmation = input("Do you want to rename this file? (yes/no): ")

    if confirmation.lower() != "yes":
        print("Rename cancelled.")
        return False

    try:
        Path(file_path).rename(destination)
        print("File renamed successfully!")
        print("Note: Update its database path separately.")
        return True

    except OSError as error:
        print(f"Rename failed: {error}")
        return False


if __name__ == "__main__":
    print("Rename Assistant is ready!")

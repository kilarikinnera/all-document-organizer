
import hashlib
from pathlib import Path
from database.db_manager import get_all_documents


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256.update(chunk)

        return sha256.hexdigest()

    except (OSError, PermissionError):
        return None


def find_duplicates():
    hash_groups = {}

    documents = get_all_documents()

    for document in documents:
        file_path = Path(document["file_path"])

        if not file_path.is_file():
            continue

        file_hash = calculate_hash(file_path)

        if file_hash:
            hash_groups.setdefault(file_hash, []).append(document)

    duplicates = [
        group for group in hash_groups.values()
        if len(group) > 1
    ]

    return duplicates


def display_duplicates():
    duplicates = find_duplicates()

    if not duplicates:
        print("No duplicate files found.")
        return

    print("\n========== DUPLICATE DOCUMENTS ==========")

    for group_number, group in enumerate(duplicates, start=1):
        print(f"\nDuplicate group {group_number}:")

        for document in group:
            print(f"ID: {document['id']}")
            print(f"Name: {document['file_name']}")
            print(f"Path: {document['file_path']}")

    print("\n==========================================")


if __name__ == "__main__":
    display_duplicates()

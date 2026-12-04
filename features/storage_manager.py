
from pathlib import Path
from database.db_manager import get_all_documents


def calculate_storage():
    documents = get_all_documents()

    total_size = 0
    valid_files = 0
    missing_files = 0

    for document in documents:
        path = Path(document["file_path"])

        if path.is_file():
            total_size += path.stat().st_size
            valid_files += 1
        else:
            missing_files += 1

    return {
        "total_bytes": total_size,
        "total_mb": round(total_size / (1024 * 1024), 2),
        "total_gb": round(total_size / (1024 * 1024 * 1024), 3),
        "valid_files": valid_files,
        "missing_files": missing_files
    }


def display_storage():
    storage = calculate_storage()

    print("\n========== STORAGE REPORT ==========")
    print(f"Total storage: {storage['total_mb']} MB")
    print(f"Total storage: {storage['total_gb']} GB")
    print(f"Available documents: {storage['valid_files']}")
    print(f"Missing files: {storage['missing_files']}")
    print("====================================")


if __name__ == "__main__":
    display_storage()

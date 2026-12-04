
from pathlib import Path
import hashlib

from database.db_manager import add_document, get_connection


SUPPORTED_EXTENSIONS = {
    ".pdf", ".doc", ".docx",
    ".xls", ".xlsx",
    ".ppt", ".pptx",
    ".txt", ".csv",
    ".jpg", ".jpeg", ".png",
    ".gif", ".bmp", ".webp"
}


def calculate_file_hash(file_path):
    """Calculate SHA-256 hash of a file."""

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def validate_document(file_path):
    """Validate document existence and format."""

    path = Path(file_path).expanduser()

    if not path.is_file():
        return False, "File does not exist."

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        return False, "Unsupported file format."

    return True, "File is valid."


def is_duplicate_hash(file_hash):
    """Check for duplicate file content."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id, file_name FROM documents WHERE file_hash = ?",
            (file_hash,)
        )

        return cursor.fetchone()


def import_single_document(file_path, notes=""):
    """Import one document and detect duplicates."""

    path = Path(file_path).expanduser()

    is_valid, message = validate_document(path)

    if not is_valid:
        print(f"Import failed: {message}")

        if message == "Unsupported file format.":
            return "unsupported"

        return "missing"

    try:
        file_hash = calculate_file_hash(path)

        existing_document = is_duplicate_hash(file_hash)

        if existing_document:
            print("\nDuplicate document detected!")
            print(f"Existing document: {existing_document['file_name']}")
            return "duplicate"

        document_id = add_document(
            path,
            notes,
            file_hash=file_hash
        )

        if document_id is not None:
            print(f"Imported successfully: {path.name}")
            return "success"

        return "failed"

    except OSError as error:
        print(f"Could not read file: {error}")
        return "failed"


def import_multiple_documents(file_paths):
    """Import multiple files and generate a detailed report."""

    file_paths = list(file_paths)

    total_files = len(file_paths)

    report = {
        "success": 0,
        "duplicate": 0,
        "unsupported": 0,
        "missing": 0,
        "failed": 0
    }

    if total_files == 0:
        print("No files selected.")
        return report

    print("\n========== DOCUMENT IMPORT ==========")
    print(f"Total files: {total_files}")

    for index, file_path in enumerate(file_paths, start=1):

        print("\n-----------------------------------")
        print(f"Processing file {index} of {total_files}")
        print(f"File: {file_path}")
        print("-----------------------------------")

        result = import_single_document(file_path)

        report[result] += 1

        percentage = (index / total_files) * 100

        print(f"Progress: {index}/{total_files} ({percentage:.1f}%)")

    print("\n========== IMPORT SUMMARY ==========")
    print(f"Total files:         {total_files}")
    print(f"Successful imports:  {report['success']}")
    print(f"Duplicate files:     {report['duplicate']}")
    print(f"Unsupported files:   {report['unsupported']}")
    print(f"Missing files:       {report['missing']}")
    print(f"Failed imports:      {report['failed']}")
    print("====================================")

    return report


if __name__ == "__main__":
    print("Document Importer is ready!")
    print(f"Supported formats: {len(SUPPORTED_EXTENSIONS)}")

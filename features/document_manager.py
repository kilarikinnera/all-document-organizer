
from pathlib import Path
import sys

# Allow this file to access our database module
PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))

from database.db_manager import (
    add_document,
    get_all_documents,
    search_documents,
    delete_document,
    display_documents
)


def import_document(file_path, notes=""):
    """Register a document from the computer."""

    path = Path(file_path).expanduser()

    if not path.is_file():
        print("Error: File does not exist.")
        return None

    return add_document(path, notes)


def view_documents():
    """Display all registered documents."""

    documents = get_all_documents()
    display_documents(documents)


def find_documents(search_text):
    """Search for documents."""

    results = search_documents(search_text)
    display_documents(results)


def remove_document(document_id):
    """Remove a document record from the database."""

    return delete_document(document_id)


if __name__ == "__main__":
    print("================================")
    print("   ALL DOCUMENT ORGANIZER")
    print("       DOCUMENT MANAGER")
    print("================================")

    print("\n1. View all documents")
    print("2. Search documents")
    print("3. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        view_documents()

    elif choice == "2":
        search_text = input("Enter document name or keyword: ")
        find_documents(search_text)

    elif choice == "3":
        print("Exiting Document Manager.")

    else:
        print("Invalid choice.")

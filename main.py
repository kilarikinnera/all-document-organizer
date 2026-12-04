
from pathlib import Path

from database.init_db import initialize_all

from features.dashboard import show_dashboard
from features.document_manager import view_documents
from features.universal_search import (
    search_by_name,
    display_search_results
)
from features.categories import display_categories
from features.tags import display_tags
from features.favorites import display_favorites
from features.featured import display_featured_documents
from features.important_dates import display_important_dates
from features.activity_history import display_activity_history
from features.recycle_bin import display_recycle_bin
from features.app_info import show_app_info
from features.settings import initialize_settings, get_settings

from features.document_importer import import_multiple_documents


def show_menu():
    print("\n========== MAIN MENU ==========")
    print("1. Dashboard")
    print("2. All Documents")
    print("3. Search Documents")
    print("4. Categories")
    print("5. Tags")
    print("6. Favorites")
    print("7. Featured Documents")
    print("8. Important Dates")
    print("9. Activity History")
    print("10. Recycle Bin")
    print("11. Application Settings")
    print("12. About")
    print("13. Import Documents")
    print("0. Exit")
    print("===============================")


def import_documents_menu():
    """Get file paths and import multiple documents."""

    print("\n========== IMPORT DOCUMENTS ==========")
    print("Enter one document path per line.")
    print("Type DONE when you have entered all paths.")

    file_paths = []

    while True:
        file_path = input("\nEnter file path: ").strip()

        if file_path.upper() == "DONE":
            break

        if file_path:
            file_paths.append(Path(file_path.strip('"')))

    if not file_paths:
        print("\nNo files selected.")
        return

    import_multiple_documents(file_paths)


def main():
    initialize_all()
    initialize_settings()

    print("\nWelcome to All Document Organizer!")

    while True:
        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            show_dashboard()

        elif choice == "2":
            view_documents()

        elif choice == "3":
            keyword = input("Enter document name: ")
            results = search_by_name(keyword)
            display_search_results(results)

        elif choice == "4":
            display_categories()

        elif choice == "5":
            display_tags()

        elif choice == "6":
            display_favorites()

        elif choice == "7":
            display_featured_documents()

        elif choice == "8":
            display_important_dates()

        elif choice == "9":
            display_activity_history()

        elif choice == "10":
            display_recycle_bin()

        elif choice == "11":
            print("\nApplication Settings:")
            for name, value in get_settings().items():
                print(f"{name}: {value}")

        elif choice == "12":
            show_app_info()

        elif choice == "13":
            import_documents_menu()

        elif choice == "0":
            print("\nThank you for using All Document Organizer!")
            break

        else:
            print("\nInvalid choice. Please enter a number from the menu.")


if __name__ == "__main__":
    main()

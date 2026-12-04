
from collections import Counter

from database.db_manager import get_all_documents
from features.favorites import get_favorite_documents
from features.featured import get_featured_documents
from features.important_dates import get_important_dates
from features.storage_manager import calculate_storage
from features.categories import get_all_categories


def show_dashboard():
    documents = get_all_documents()
    favorites = get_favorite_documents()
    featured = get_featured_documents()
    important_dates = get_important_dates()
    storage = calculate_storage()
    categories = get_all_categories()

    print("\n=============================================")
    print("       ALL DOCUMENT ORGANIZER")
    print("=============================================")

    print(f"\nTotal documents: {len(documents)}")
    print(f"Favorites: {len(favorites)}")
    print(f"Featured documents: {len(featured)}")
    print(f"Important dates: {len(important_dates)}")

    print("\n--------------- STORAGE ----------------")
    print(f"Storage used: {storage['total_mb']} MB")
    print(f"Storage used: {storage['total_gb']} GB")
    print(f"Available files: {storage['valid_files']}")
    print(f"Missing files: {storage['missing_files']}")

    print("\n----------- DOCUMENT TYPES -------------")

    if documents:
        file_types = Counter(
            (document["file_type"] or "Unknown").upper()
            for document in documents
        )

        for file_type, count in sorted(file_types.items()):
            print(f"{file_type}: {count}")
    else:
        print("No documents available.")

    print("\n------------- CATEGORIES ---------------")

    if categories:
        for category in categories:
            print(f"- {category['name']}")
    else:
        print("No categories available.")

    print("\n--------- RECENT DOCUMENTS -------------")

    if documents:
        for document in documents[:5]:
            print(
                f"- {document['file_name']} "
                f"({document['file_type']})"
            )
    else:
        print("No documents have been added yet.")

    print("\n=============================================")

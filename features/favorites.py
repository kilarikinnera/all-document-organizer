
from database.db_manager import get_connection


def add_to_favorites(document_id):
    """Mark a document as a favorite."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE documents
            SET is_favorite = 1
            WHERE id = ?
        """, (document_id,))

        if cursor.rowcount == 0:
            print("Document not found.")
            return False

    print("Document added to favorites!")
    return True


def remove_from_favorites(document_id):
    """Remove a document from favorites."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE documents
            SET is_favorite = 0
            WHERE id = ?
        """, (document_id,))

        if cursor.rowcount == 0:
            print("Document not found.")
            return False

    print("Document removed from favorites!")
    return True


def get_favorite_documents():
    """Return all favorite documents."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM documents
            WHERE is_favorite = 1
            ORDER BY date_added DESC
        """)

        return cursor.fetchall()


def display_favorites():
    """Display all favorite documents."""

    favorites = get_favorite_documents()

    if not favorites:
        print("You have no favorite documents yet.")
        return

    print("\n========== FAVORITE DOCUMENTS ==========")

    for document in favorites:
        print(f"\nID: {document['id']}")
        print(f"Name: {document['file_name']}")
        print(f"Type: {document['file_type']}")
        print(f"Path: {document['file_path']}")

    print("\n========================================")


if __name__ == "__main__":
    print("Favorites Management is ready!")
    print("Available functions:")
    print("- Add documents to favorites")
    print("- Remove documents from favorites")
    print("- View favorite documents")

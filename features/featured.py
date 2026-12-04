
from database.db_manager import get_connection


def add_to_featured(document_id):
    """Mark a document as featured."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE documents
            SET is_featured = 1
            WHERE id = ?
        """, (document_id,))

        if cursor.rowcount == 0:
            print("Document not found.")
            return False

    print("Document added to Featured successfully!")
    return True


def remove_from_featured(document_id):
    """Remove a document from Featured."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE documents
            SET is_featured = 0
            WHERE id = ?
        """, (document_id,))

        if cursor.rowcount == 0:
            print("Document not found.")
            return False

    print("Document removed from Featured.")
    return True


def get_featured_documents():
    """Return all featured documents."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM documents
            WHERE is_featured = 1
            ORDER BY date_added DESC
        """)

        return cursor.fetchall()


def display_featured_documents():
    """Display all featured documents."""

    documents = get_featured_documents()

    if not documents:
        print("No featured documents available.")
        return

    print("\n========== FEATURED DOCUMENTS ==========")

    for document in documents:
        print(f"\nID: {document['id']}")
        print(f"Name: {document['file_name']}")
        print(f"Type: {document['file_type']}")
        print(f"Path: {document['file_path']}")

    print("\n========================================")


if __name__ == "__main__":
    print("Featured Documents Management is ready!")
    print("Available functions:")
    print("- Add documents to Featured")
    print("- Remove documents from Featured")
    print("- View Featured Documents")

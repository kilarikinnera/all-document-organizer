
from database.db_manager import get_connection
from datetime import datetime


def initialize_recycle_bin():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS recycle_bin (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                file_name TEXT NOT NULL,
                file_path TEXT NOT NULL,
                deleted_at TEXT NOT NULL
            )
        """)

    print("Recycle Bin initialized!")


def move_to_recycle_bin(document_id):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM documents WHERE id = ?
        """, (document_id,))

        document = cursor.fetchone()

        if document is None:
            print("Document not found.")
            return False

        cursor.execute("""
            INSERT INTO recycle_bin
            (document_id, file_name, file_path, deleted_at)
            VALUES (?, ?, ?, ?)
        """, (
            document["id"],
            document["file_name"],
            document["file_path"],
            datetime.now().isoformat(timespec="seconds")
        ))

        cursor.execute("""
            DELETE FROM documents WHERE id = ?
        """, (document_id,))

    print("Document moved to Recycle Bin.")
    return True


def get_recycled_documents():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM recycle_bin
            ORDER BY deleted_at DESC
        """)

        return cursor.fetchall()


def display_recycle_bin():
    documents = get_recycled_documents()

    if not documents:
        print("Recycle Bin is empty.")
        return

    print("\n========== RECYCLE BIN ==========")

    for document in documents:
        print(f"\nID: {document['id']}")
        print(f"Name: {document['file_name']}")
        print(f"Deleted: {document['deleted_at']}")

    print("\n=================================")


if __name__ == "__main__":
    initialize_recycle_bin()
    print("Recycle Bin module is ready!")


from database.db_manager import get_connection


def initialize_metadata():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS document_metadata (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                metadata_key TEXT NOT NULL,
                metadata_value TEXT DEFAULT '',
                FOREIGN KEY (document_id) REFERENCES documents(id),
                UNIQUE(document_id, metadata_key)
            )
        """)

    print("Document Metadata initialized!")


def add_metadata(document_id, key, value):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id FROM documents WHERE id = ?
        """, (document_id,))

        if cursor.fetchone() is None:
            print("Document not found.")
            return False

        cursor.execute("""
            INSERT INTO document_metadata
            (document_id, metadata_key, metadata_value)
            VALUES (?, ?, ?)
            ON CONFLICT(document_id, metadata_key)
            DO UPDATE SET metadata_value = excluded.metadata_value
        """, (document_id, key, value))

    print("Metadata saved successfully!")
    return True


def get_metadata(document_id):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT metadata_key, metadata_value
            FROM document_metadata
            WHERE document_id = ?
            ORDER BY metadata_key
        """, (document_id,))

        return cursor.fetchall()


def display_metadata(document_id):
    metadata = get_metadata(document_id)

    if not metadata:
        print("No metadata found.")
        return

    print("\n========== DOCUMENT METADATA ==========")

    for item in metadata:
        print(f"{item['metadata_key']}: {item['metadata_value']}")

    print("========================================")


if __name__ == "__main__":
    initialize_metadata()
    print("Metadata Manager is ready!")

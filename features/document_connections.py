
from database.db_manager import get_connection


def connect_documents(document_id, related_document_id, relationship="Related"):
    """Create a connection between two documents."""

    if document_id == related_document_id:
        print("A document cannot be connected to itself.")
        return False

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id FROM documents
            WHERE id IN (?, ?)
        """, (document_id, related_document_id))

        if len(cursor.fetchall()) != 2:
            print("One or both documents were not found.")
            return False

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS document_connections (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                related_document_id INTEGER NOT NULL,
                relationship TEXT DEFAULT 'Related',
                FOREIGN KEY (document_id) REFERENCES documents(id),
                FOREIGN KEY (related_document_id) REFERENCES documents(id),
                UNIQUE(document_id, related_document_id)
            )
        """)

        try:
            cursor.execute("""
                INSERT INTO document_connections
                (document_id, related_document_id, relationship)
                VALUES (?, ?, ?)
            """, (document_id, related_document_id, relationship))

        except Exception:
            print("These documents may already be connected.")
            return False

    print("Documents connected successfully!")
    return True


def get_connected_documents(document_id):
    """Get all documents connected to a document."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT documents.id, documents.file_name,
                   document_connections.relationship
            FROM document_connections
            JOIN documents
            ON documents.id = document_connections.related_document_id
            WHERE document_connections.document_id = ?

            UNION

            SELECT documents.id, documents.file_name,
                   document_connections.relationship
            FROM document_connections
            JOIN documents
            ON documents.id = document_connections.document_id
            WHERE document_connections.related_document_id = ?
        """, (document_id, document_id))

        return cursor.fetchall()


def display_connected_documents(document_id):
    """Display documents connected to a selected document."""

    documents = get_connected_documents(document_id)

    if not documents:
        print("No connected documents found.")
        return

    print("\n========== CONNECTED DOCUMENTS ==========")

    for document in documents:
        print(f"\nID: {document['id']}")
        print(f"Name: {document['file_name']}")
        print(f"Relationship: {document['relationship']}")

    print("\n==========================================")


def remove_connection(document_id, related_document_id):
    """Remove a connection between two documents."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM document_connections
            WHERE (document_id = ? AND related_document_id = ?)
               OR (document_id = ? AND related_document_id = ?)
        """, (
            document_id, related_document_id,
            related_document_id, document_id
        ))

        if cursor.rowcount == 0:
            print("Connection not found.")
            return False

    print("Document connection removed.")
    return True


if __name__ == "__main__":
    print("Document Connections module is ready!")
    print("Available functions:")
    print("- Connect two documents")
    print("- View connected documents")
    print("- Remove a connection")

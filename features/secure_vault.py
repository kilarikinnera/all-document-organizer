
from database.db_manager import get_connection


def initialize_vault():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS vault_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL UNIQUE,
                date_added TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (document_id) REFERENCES documents(id)
            )
        """)
    print("Secure Vault initialized!")


def add_to_vault(document_id):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id FROM documents WHERE id = ?",
            (document_id,)
        )

        if cursor.fetchone() is None:
            print("Document not found.")
            return False

        try:
            cursor.execute("""
                INSERT INTO vault_items (document_id)
                VALUES (?)
            """, (document_id,))
        except Exception:
            print("Document is already in the vault.")
            return False

    print("Document added to vault.")
    return True


def get_vault_documents():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT documents.*
            FROM documents
            JOIN vault_items
            ON documents.id = vault_items.document_id
            ORDER BY vault_items.date_added DESC
        """)

        return cursor.fetchall()


def remove_from_vault(document_id):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM vault_items
            WHERE document_id = ?
        """, (document_id,))

        if cursor.rowcount == 0:
            print("Document not found in vault.")
            return False

    print("Document removed from vault.")
    return True


if __name__ == "__main__":
    initialize_vault()
    print("Secure Vault module is ready!")


import sqlite3
from pathlib import Path
from datetime import datetime


# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Database location
DATABASE_PATH = BASE_DIR / "database" / "documents.db"


def get_connection():
    """Create and return a database connection."""

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    """Create database tables and update existing databases."""

    with get_connection() as connection:
        cursor = connection.cursor()

        # Documents table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_name TEXT NOT NULL,
                file_path TEXT NOT NULL UNIQUE,
                file_type TEXT,
                file_size INTEGER DEFAULT 0,
                date_added TEXT NOT NULL,
                is_favorite INTEGER DEFAULT 0,
                notes TEXT,
                is_featured INTEGER DEFAULT 0,
                file_hash TEXT
            )
        """)

        # Categories table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                description TEXT
            )
        """)

        # Tags table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tags (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE
            )
        """)

        # Document-category connections
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS document_categories (
                document_id INTEGER NOT NULL,
                category_id INTEGER NOT NULL,
                PRIMARY KEY (document_id, category_id),
                FOREIGN KEY (document_id) REFERENCES documents(id),
                FOREIGN KEY (category_id) REFERENCES categories(id)
            )
        """)

        # Document-tag connections
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS document_tags (
                document_id INTEGER NOT NULL,
                tag_id INTEGER NOT NULL,
                PRIMARY KEY (document_id, tag_id),
                FOREIGN KEY (document_id) REFERENCES documents(id),
                FOREIGN KEY (tag_id) REFERENCES tags(id)
            )
        """)

        # Update existing databases safely
        cursor.execute("PRAGMA table_info(documents)")
        columns = [row["name"] for row in cursor.fetchall()]

        if "is_featured" not in columns:
            cursor.execute("""
                ALTER TABLE documents
                ADD COLUMN is_featured INTEGER DEFAULT 0
            """)

        if "file_hash" not in columns:
            cursor.execute("""
                ALTER TABLE documents
                ADD COLUMN file_hash TEXT
            """)

    print("Database initialized successfully!")


def add_document(file_path, notes="", file_hash=None):
    """Add a document record with optional SHA-256 hash."""

    path = Path(file_path).expanduser()

    if not path.is_file():
        print("Error: The selected file does not exist.")
        return None

    file_name = path.name
    file_type = path.suffix.lower()
    file_size = path.stat().st_size
    date_added = datetime.now().isoformat(timespec="seconds")

    try:
        with get_connection() as connection:
            cursor = connection.cursor()

            # Prevent duplicate content when a hash is provided
            if file_hash:
                cursor.execute("""
                    SELECT id, file_name
                    FROM documents
                    WHERE file_hash = ?
                """, (file_hash,))

                existing = cursor.fetchone()

                if existing:
                    print(
                        f"Duplicate content found: "
                        f"{existing['file_name']}"
                    )
                    return None

            cursor.execute("""
                INSERT INTO documents (
                    file_name,
                    file_path,
                    file_type,
                    file_size,
                    date_added,
                    notes,
                    file_hash
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                file_name,
                str(path.resolve()),
                file_type,
                file_size,
                date_added,
                notes,
                file_hash
            ))

            document_id = cursor.lastrowid

        print(f"Document added successfully! ID: {document_id}")

        return document_id

    except sqlite3.IntegrityError:
        print("This document is already registered.")
        return None

    except (sqlite3.Error, OSError) as error:
        print(f"Database error: {error}")
        return None


def get_all_documents():
    """Return all documents, newest first."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM documents
            ORDER BY date_added DESC
        """)

        return cursor.fetchall()


def search_documents(search_text):
    """Search document names, types, paths, and notes."""

    search_text = search_text.strip()

    if not search_text:
        return []

    search_pattern = f"%{search_text}%"

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM documents
            WHERE file_name LIKE ?
               OR file_type LIKE ?
               OR file_path LIKE ?
               OR notes LIKE ?
            ORDER BY date_added DESC
        """, (
            search_pattern,
            search_pattern,
            search_pattern,
            search_pattern
        ))

        return cursor.fetchall()


def delete_document(document_id):
    """Delete a database record, not the original computer file."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM documents WHERE id = ?",
            (document_id,)
        )

        if cursor.rowcount == 0:
            print("Document not found.")
            return False

        print("Document record deleted successfully.")

        return True


def display_documents(documents):
    """Display document records."""

    if not documents:
        print("No documents found.")
        return

    print("\n========== YOUR DOCUMENTS ==========")

    for document in documents:
        print(f"\nID: {document['id']}")
        print(f"Name: {document['file_name']}")
        print(f"Type: {document['file_type']}")
        print(f"Size: {document['file_size']} bytes")
        print(f"Added: {document['date_added']}")
        print(
            f"Favorite: "
            f"{'Yes' if document['is_favorite'] else 'No'}"
        )
        print(
            f"Featured: "
            f"{'Yes' if document['is_featured'] else 'No'}"
        )

    print("\n====================================")


if __name__ == "__main__":
    initialize_database()

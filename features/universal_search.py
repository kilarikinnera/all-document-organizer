
from database.db_manager import get_connection


def search_by_name(search_text):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM documents
            WHERE file_name LIKE ?
            ORDER BY date_added DESC
        """, (f"%{search_text}%",))

        return cursor.fetchall()


def search_by_type(file_type):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM documents
            WHERE file_type LIKE ?
            ORDER BY date_added DESC
        """, (f"%{file_type}%",))

        return cursor.fetchall()


def search_by_notes(keyword):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM documents
            WHERE notes LIKE ?
            ORDER BY date_added DESC
        """, (f"%{keyword}%",))

        return cursor.fetchall()


def display_search_results(results):
    if not results:
        print("No matching documents found.")
        return

    for document in results:
        print(f"\nID: {document['id']}")
        print(f"Name: {document['file_name']}")
        print(f"Type: {document['file_type']}")
        print(f"Path: {document['file_path']}")


if __name__ == "__main__":
    print("Universal Search module is ready!")

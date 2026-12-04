from datetime import datetime, date
from database.db_manager import get_connection


def initialize_important_dates():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS important_dates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                event_name TEXT NOT NULL,
                event_date TEXT NOT NULL,
                notes TEXT DEFAULT '',
                FOREIGN KEY (document_id) REFERENCES documents(id)
            )
        """)


def add_important_date(document_id, event_name, event_date, notes=""):
    initialize_important_dates()

    try:
        parsed_date = datetime.strptime(
            event_date, "%Y-%m-%d"
        ).date()
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD format.")
        return False

    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT id FROM documents WHERE id = ?",
            (document_id,)
        )

        if cursor.fetchone() is None:
            print("Document not found.")
            return False

        cursor.execute("""
            INSERT INTO important_dates
            (document_id, event_name, event_date, notes)
            VALUES (?, ?, ?, ?)
        """, (document_id, event_name, parsed_date.isoformat(), notes))

    print("Important date added successfully!")
    return True


def get_important_dates():
    initialize_important_dates()

    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT important_dates.*, documents.file_name
            FROM important_dates
            JOIN documents
            ON important_dates.document_id = documents.id
            ORDER BY important_dates.event_date ASC
        """)
        return cursor.fetchall()


def display_important_dates():
    dates = get_important_dates()

    if not dates:
        print("No important dates found.")
        return

    today = date.today()

    print("\n========== IMPORTANT DATES ==========")

    for item in dates:
        event_date = date.fromisoformat(item["event_date"])
        days_remaining = (event_date - today).days

        if days_remaining < 0:
            status = "Expired / Past"
        elif days_remaining == 0:
            status = "Today"
        else:
            status = f"{days_remaining} days remaining"

        print(f"\nDocument: {item['file_name']}")
        print(f"Event: {item['event_name']}")
        print(f"Date: {item['event_date']}")
        print(f"Status: {status}")
        print(f"Notes: {item['notes']}")

    print("\n======================================")


if __name__ == "__main__":
    initialize_important_dates()
    print("Important Dates Management is ready!")
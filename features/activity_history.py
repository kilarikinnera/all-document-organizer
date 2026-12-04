
from database.db_manager import get_connection
from datetime import datetime


def initialize_activity_history():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS activity_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                action TEXT NOT NULL,
                document_id INTEGER,
                details TEXT DEFAULT '',
                activity_time TEXT NOT NULL,
                FOREIGN KEY (document_id) REFERENCES documents(id)
            )
        """)

    print("Activity History initialized!")


def record_activity(action, document_id=None, details=""):
    activity_time = datetime.now().isoformat(timespec="seconds")

    with get_connection() as connection:
        connection.execute("""
            INSERT INTO activity_history
            (action, document_id, details, activity_time)
            VALUES (?, ?, ?, ?)
        """, (action, document_id, details, activity_time))

    print("Activity recorded.")


def get_activity_history():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT activity_history.*, documents.file_name
            FROM activity_history
            LEFT JOIN documents
            ON activity_history.document_id = documents.id
            ORDER BY activity_history.activity_time DESC
        """)

        return cursor.fetchall()


def display_activity_history():
    activities = get_activity_history()

    if not activities:
        print("No activity recorded.")
        return

    print("\n========== ACTIVITY HISTORY ==========")

    for activity in activities:
        print(f"\nAction: {activity['action']}")
        print(f"Document: {activity['file_name'] or 'N/A'}")
        print(f"Details: {activity['details']}")
        print(f"Time: {activity['activity_time']}")

    print("\n======================================")


if __name__ == "__main__":
    initialize_activity_history()
    print("Activity History module is ready!")

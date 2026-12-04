
from database.db_manager import get_connection


DEFAULT_SETTINGS = {
    "theme": "light",
    "app_name": "All Document Organizer",
    "language": "English",
    "auto_lock": "enabled",
    "backup_reminders": "enabled"
}


def initialize_settings():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS app_settings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                setting_name TEXT NOT NULL UNIQUE,
                setting_value TEXT NOT NULL
            )
        """)

        for name, value in DEFAULT_SETTINGS.items():
            connection.execute("""
                INSERT OR IGNORE INTO app_settings
                (setting_name, setting_value)
                VALUES (?, ?)
            """, (name, value))

    print("Application settings initialized!")


def get_settings():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT setting_name, setting_value
            FROM app_settings
        """)

        return {
            row["setting_name"]: row["setting_value"]
            for row in cursor.fetchall()
        }


def update_setting(name, value):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE app_settings
            SET setting_value = ?
            WHERE setting_name = ?
        """, (str(value), name))

        if cursor.rowcount == 0:
            print("Setting not found.")
            return False

    print("Setting updated!")
    return True


if __name__ == "__main__":
    initialize_settings()
    print(get_settings())

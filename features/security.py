
from database.db_manager import get_connection


def initialize_security_settings():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS security_settings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                setting_name TEXT NOT NULL UNIQUE,
                setting_value TEXT NOT NULL
            )
        """)

        settings = [
            ("auto_lock", "enabled"),
            ("lock_timeout_minutes", "5"),
            ("privacy_mode", "enabled")
        ]

        connection.executemany("""
            INSERT OR IGNORE INTO security_settings
            (setting_name, setting_value)
            VALUES (?, ?)
        """, settings)

    print("Security settings initialized!")


def get_security_settings():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT setting_name, setting_value
            FROM security_settings
        """)

        return cursor.fetchall()


def update_security_setting(name, value):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE security_settings
            SET setting_value = ?
            WHERE setting_name = ?
        """, (str(value), name))

        if cursor.rowcount == 0:
            print("Security setting not found.")
            return False

    print("Security setting updated.")
    return True


if __name__ == "__main__":
    initialize_security_settings()
    print("Security module is ready!")

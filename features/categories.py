
from database.db_manager import get_connection


# Default categories for All Document Organizer
DEFAULT_CATEGORIES = [
    "Personal",
    "Education",
    "Work",
    "Finance",
    "Banking",
    "Medical",
    "Legal",
    "Government",
    "Business",
    "Property",
    "Insurance",
    "Travel",
    "Certificates",
    "Receipts",
    "Bills",
    "Projects",
    "Miscellaneous"
]


def initialize_categories():
    """Add default categories if they do not already exist."""

    with get_connection() as connection:
        cursor = connection.cursor()

        for category in DEFAULT_CATEGORIES:
            cursor.execute("""
                INSERT OR IGNORE INTO categories (name)
                VALUES (?)
            """, (category,))

    print("Default categories initialized successfully!")


def add_category(name, description=""):
    """Add a new custom category."""

    name = name.strip()

    if not name:
        print("Category name cannot be empty.")
        return False

    try:
        with get_connection() as connection:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO categories (name, description)
                VALUES (?, ?)
            """, (name, description))

        print(f"Category '{name}' added successfully!")
        return True

    except Exception as error:
        print(f"Could not add category: {error}")
        return False


def get_all_categories():
    """Return all available categories."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM categories
            ORDER BY name
        """)

        return cursor.fetchall()


def display_categories():
    """Display all categories."""

    categories = get_all_categories()

    if not categories:
        print("No categories available.")
        return

    print("\n========== DOCUMENT CATEGORIES ==========")

    for category in categories:
        print(
            f"{category['id']}. {category['name']}"
        )

        if category["description"]:
            print(f"   Description: {category['description']}")

    print("=========================================")


def rename_category(category_id, new_name):
    """Rename an existing category."""

    new_name = new_name.strip()

    if not new_name:
        print("Category name cannot be empty.")
        return False

    try:
        with get_connection() as connection:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE categories
                SET name = ?
                WHERE id = ?
            """, (new_name, category_id))

            if cursor.rowcount == 0:
                print("Category not found.")
                return False

        print("Category renamed successfully!")
        return True

    except Exception as error:
        print(f"Could not rename category: {error}")
        return False


def delete_category(category_id):
    """Delete a category and its document connections."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM document_categories WHERE category_id = ?",
            (category_id,)
        )

        cursor.execute(
            "DELETE FROM categories WHERE id = ?",
            (category_id,)
        )

        if cursor.rowcount == 0:
            print("Category not found.")
            return False

    print("Category deleted successfully!")
    return True


if __name__ == "__main__":
    initialize_categories()
    display_categories()


from database.db_manager import get_connection


def add_tag(name):
    """Create a new tag."""

    name = name.strip()

    if not name:
        print("Tag name cannot be empty.")
        return False

    try:
        with get_connection() as connection:
            connection.execute("""
                INSERT INTO tags (name)
                VALUES (?)
            """, (name,))

        print(f"Tag '{name}' added successfully!")
        return True

    except Exception as error:
        print(f"Could not add tag: {error}")
        return False


def get_all_tags():
    """Return all tags."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM tags
            ORDER BY name
        """)

        return cursor.fetchall()


def display_tags():
    """Display all available tags."""

    tags = get_all_tags()

    if not tags:
        print("No tags available.")
        return

    print("\n========== DOCUMENT TAGS ==========")

    for tag in tags:
        print(f"{tag['id']}. {tag['name']}")

    print("===================================")


def rename_tag(tag_id, new_name):
    """Rename an existing tag."""

    new_name = new_name.strip()

    if not new_name:
        print("Tag name cannot be empty.")
        return False

    try:
        with get_connection() as connection:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE tags
                SET name = ?
                WHERE id = ?
            """, (new_name, tag_id))

            if cursor.rowcount == 0:
                print("Tag not found.")
                return False

        print("Tag renamed successfully!")
        return True

    except Exception as error:
        print(f"Could not rename tag: {error}")
        return False


def delete_tag(tag_id):
    """Delete a tag and its document assignments."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM document_tags
            WHERE tag_id = ?
        """, (tag_id,))

        cursor.execute("""
            DELETE FROM tags
            WHERE id = ?
        """, (tag_id,))

        if cursor.rowcount == 0:
            print("Tag not found.")
            return False

    print("Tag deleted successfully!")
    return True


def assign_tag_to_document(document_id, tag_id):
    """Assign a tag to a document."""

    try:
        with get_connection() as connection:
            connection.execute("""
                INSERT INTO document_tags (document_id, tag_id)
                VALUES (?, ?)
            """, (document_id, tag_id))

        print("Tag assigned to document successfully!")
        return True

    except Exception as error:
        print(f"Could not assign tag: {error}")
        return False


def remove_tag_from_document(document_id, tag_id):
    """Remove a tag assignment without deleting the tag."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM document_tags
            WHERE document_id = ? AND tag_id = ?
        """, (document_id, tag_id))

        if cursor.rowcount == 0:
            print("Tag assignment not found.")
            return False

    print("Tag removed from document successfully!")
    return True


def get_document_tags(document_id):
    """Get all tags assigned to a document."""

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT tags.id, tags.name
            FROM tags
            INNER JOIN document_tags
                ON tags.id = document_tags.tag_id
            WHERE document_tags.document_id = ?
            ORDER BY tags.name
        """, (document_id,))

        return cursor.fetchall()


if __name__ == "__main__":
    print("Tag Management is ready!")
    print("Available functions:")
    print("- Add tags")
    print("- View tags")
    print("- Rename tags")
    print("- Delete tags")
    print("- Assign tags to documents")
    print("- Remove tag assignments")

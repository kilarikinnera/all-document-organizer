
APP_NAME = "All Document Organizer"
TAGLINE = "Your Documents. Your Device. Your Privacy."

VERSION = "1.0.0"
DEVELOPER = "All Document Organizer Team"

DESCRIPTION = """
All Document Organizer is a privacy-first document management application.

Its goal is to help users:
- Organize documents.
- Search and find files.
- Manage important dates.
- Identify duplicate files.
- Create backups.
- Manage document categories and tags.
- Keep related documents connected.

The application is being developed with a local-first approach.
"""


def show_app_info():
    print("\n" + "=" * 45)
    print(APP_NAME)
    print(TAGLINE)
    print("=" * 45)
    print(f"Version: {VERSION}")
    print(f"Developer: {DEVELOPER}")
    print(DESCRIPTION)
    print("=" * 45)


if __name__ == "__main__":
    show_app_info()

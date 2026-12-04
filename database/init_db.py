from database.db_manager import initialize_database
from features.categories import initialize_categories
from features.secure_vault import initialize_vault
from features.security import initialize_security_settings
from features.activity_history import initialize_activity_history
from features.recycle_bin import initialize_recycle_bin
from features.metadata_manager import initialize_metadata
from features.important_dates import initialize_important_dates


def initialize_all():
    print("\nInitializing All Document Organizer...")

    initialize_database()
    initialize_categories()
    initialize_vault()
    initialize_security_settings()
    initialize_activity_history()
    initialize_recycle_bin()
    initialize_metadata()
    initialize_important_dates()

    print("\nDatabase initialization completed!")


if __name__ == "__main__":
    initialize_all()
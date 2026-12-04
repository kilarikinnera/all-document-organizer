
import shutil
from pathlib import Path
from datetime import datetime


def create_backup(source_folder, backup_folder):
    source = Path(source_folder)
    destination = Path(backup_folder)

    if not source.exists() or not source.is_dir():
        print("Source folder does not exist.")
        return False

    destination.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = destination / f"backup_{timestamp}"

    try:
        shutil.copytree(source, backup_path)
        print(f"Backup created: {backup_path}")
        return True

    except Exception as error:
        print(f"Backup failed: {error}")
        return False


def restore_backup(backup_path, restore_folder):
    source = Path(backup_path)
    destination = Path(restore_folder)

    if not source.exists() or not source.is_dir():
        print("Backup folder not found.")
        return False

    if destination.exists() and any(destination.iterdir()):
        print("Restore destination is not empty. Choose an empty folder.")
        return False

    try:
        shutil.copytree(source, destination, dirs_exist_ok=True)
        print("Backup restored successfully!")
        return True

    except Exception as error:
        print(f"Restore failed: {error}")
        return False


if __name__ == "__main__":
    print("Backup Manager is ready!")
    print("Available functions:")
    print("- create_backup(source_folder, backup_folder)")
    print("- restore_backup(backup_path, restore_folder)")

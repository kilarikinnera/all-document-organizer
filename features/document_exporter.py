
import csv
from database.db_manager import get_all_documents
from pathlib import Path


def export_documents_to_csv(output_path):
    documents = get_all_documents()

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    try:
        with output.open(
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "ID",
                "File Name",
                "File Path",
                "File Type",
                "File Size",
                "Date Added",
                "Notes"
            ])

            for document in documents:
                writer.writerow([
                    document["id"],
                    document["file_name"],
                    document["file_path"],
                    document["file_type"],
                    document["file_size"],
                    document["date_added"],
                    document["notes"]
                ])

        print(f"Export successful: {output}")
        return True

    except OSError as error:
        print(f"Export failed: {error}")
        return False


if __name__ == "__main__":
    print("Document Exporter is ready!")
    print("Use export_documents_to_csv('exports/documents.csv')")

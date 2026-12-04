
from pathlib import Path
import tempfile
import uuid

from features.document_importer import import_multiple_documents


def test_duplicate_detection():

    with tempfile.TemporaryDirectory() as temp_dir:

        folder = Path(temp_dir)

        # Generate unique content for every test run
        test_content = (
            "Duplicate detection test "
            + str(uuid.uuid4())
        )

        file1 = folder / "test_document1.txt"
        file2 = folder / "test_document2.txt"

        file1.write_text(test_content, encoding="utf-8")
        file2.write_text(test_content, encoding="utf-8")

        print("\nTesting duplicate detection...")

        report = import_multiple_documents([
            file1,
            file2
        ])

        print("\n========== TEST RESULT ==========")
        print(f"Successful: {report['success']}")
        print(f"Duplicates: {report['duplicate']}")

        if report["success"] == 1 and report["duplicate"] == 1:
            print("TEST PASSED!")
        else:
            print("TEST FAILED!")

        print("================================")


if __name__ == "__main__":
    test_duplicate_detection()

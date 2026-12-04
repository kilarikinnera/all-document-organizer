
from pathlib import Path


CATEGORY_RULES = {
    "Education": ["assignment", "exam", "notes", "college"],
    "Finance": ["bank", "statement", "payment", "tax"],
    "Work": ["work", "project", "meeting", "report"],
    "Medical": ["medical", "hospital", "prescription"],
    "Legal": ["contract", "agreement", "legal"],
    "Travel": ["passport", "ticket", "visa", "flight"],
    "Receipts": ["receipt", "invoice", "bill"],
}


def suggest_category(file_path):
    file_name = Path(file_path).stem.lower()

    for category, keywords in CATEGORY_RULES.items():
        for keyword in keywords:
            if keyword in file_name:
                return category

    return "Miscellaneous"


def analyze_document(file_path):
    path = Path(file_path)

    if not path.exists() or not path.is_file():
        print("File not found.")
        return None

    return {
        "file_name": path.name,
        "file_type": path.suffix.lower(),
        "suggested_category": suggest_category(file_path),
        "file_size": path.stat().st_size,
    }


def display_suggestion(file_path):
    result = analyze_document(file_path)

    if result is None:
        return

    print("\n========== SMART INBOX ==========")
    print(f"File: {result['file_name']}")
    print(f"Type: {result['file_type']}")
    print(f"Size: {result['file_size']} bytes")
    print(f"Suggested category: {result['suggested_category']}")
    print("Suggestion only: user approval is required.")
    print("=================================")


if __name__ == "__main__":
    print("Smart Inbox module is ready!")

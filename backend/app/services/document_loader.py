from pathlib import Path

import fitz


CATEGORIES = {
    "sample_1.pdf": "fixed_deposits_wealth",
    "sample_2.pdf": "payments_upi",
    "sample_3.pdf": "credit_cards",
    "sample_4.pdf": "savings_banking",
    "sample_5.pdf": "personal_loans",
    "sample_6.pdf": "kyc_security",
}


def load_pdf(pdf_path: str | Path) -> list[dict]:
    path = Path(pdf_path)
    if not path.exists():
        raise FileNotFoundError(f"Missing PDF: {path}")

    records: list[dict] = []
    category = CATEGORIES.get(path.name.lower(), "general")

    with fitz.open(path) as document:
        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text")
            if text.strip():
                records.append(
                    {
                        "text": text,
                        "metadata": {
                            "source": path.name,
                            "page": page_number,
                            "category": category,
                        },
                    }
                )
    return records


def load_directory(directory: str | Path) -> list[dict]:
    directory = Path(directory)
    records: list[dict] = []
    for pdf_path in sorted(directory.glob("*.pdf")):
        records.extend(load_pdf(pdf_path))
    return records

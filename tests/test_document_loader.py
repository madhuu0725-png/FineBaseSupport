from app.services.document_loader import CATEGORIES


def test_all_dataset_categories_are_mapped():
    assert len(CATEGORIES) == 6
    assert CATEGORIES["sample_5.pdf"] == "personal_loans"

from app.services.preprocessing import clean_text


def test_clean_text_preserves_financial_numbers():
    text = "₹1,00,000\n3.49% per month\nT+2 business days"
    cleaned = clean_text(text)
    assert "₹1,00,000" in cleaned
    assert "3.49%" in cleaned
    assert "T+2" in cleaned


def test_clean_text_removes_page_headers():
    text = "Section 1: UPI Limits\nPage 5\n₹5,000"
    cleaned = clean_text(text)
    assert "Page 5" not in cleaned

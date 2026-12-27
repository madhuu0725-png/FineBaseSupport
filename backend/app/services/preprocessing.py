import re


PAGE_HEADER_PATTERNS = [
    r"^\s*FinBase\s+(Policy|Knowledge)\s+Document\s*$",
    r"^\s*Page\s+\d+\s*$",
]


def clean_text(text: str) -> str:
    text = text.replace("\u00a0", " ").replace("\u25a1", "₹")
    text = text.replace("Rs.", "₹").replace("Rs ", "₹")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    cleaned_lines: list[str] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            cleaned_lines.append("")
            continue
        if any(re.match(pattern, line, re.IGNORECASE) for pattern in PAGE_HEADER_PATTERNS):
            continue
        cleaned_lines.append(line)

    return re.sub(r"\n+", "\n", "\n".join(cleaned_lines)).strip()

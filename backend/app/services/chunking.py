import re
from typing import Iterable

from langchain_text_splitters import RecursiveCharacterTextSplitter


SECTION_PATTERN = re.compile(
    r"(?:^|\n)(?P<section>(?:Section\s+\d+[^:\n]*|[A-Z][A-Z0-9 &/-]{3,}:))",
    re.IGNORECASE,
)


def split_records(
    records: Iterable[dict],
    chunk_size: int = 700,
    chunk_overlap: int = 100,
) -> list[dict]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", "? ", "! ", "; ", " ", ""],
    )
    chunks: list[dict] = []

    for record in records:
        text = record["text"]
        section = "General"
        section_match = SECTION_PATTERN.search(text)
        if section_match:
            section = section_match.group("section").strip()

        for position, chunk_text in enumerate(splitter.split_text(text)):
            metadata = dict(record["metadata"])
            metadata["section"] = section
            metadata["chunk_index"] = position
            chunks.append({"text": chunk_text, "metadata": metadata})

    return chunks

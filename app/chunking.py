import re
from app.config import CHUNK_SIZE, CHUNK_OVERLAP


def chunk_documents(documents):
    chunks = []

    for document in documents:
        sections = re.split(r"(?=^## \d+\.)", document["content"], flags=re.MULTILINE)

        for section_text in sections:
            section_text = section_text.strip()

            if not section_text:
                continue

            heading_match = re.match(r"^# (.+)", section_text)
            section_heading = heading_match.group(1) if heading_match else "General"

            section_match = re.match(r"^## (\d+)\.", section_text)

            section_number = section_match.group(1) if section_match else ""

            start = 0

            while start < len(section_text):
                end = start + CHUNK_SIZE
                chunk_text = section_text[start:end].strip()

                if chunk_text:
                    chunks.append({
                        "doc_id": document["doc_id"],
                        "section": section_number,
                        "text": chunk_text
                    })

                start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks
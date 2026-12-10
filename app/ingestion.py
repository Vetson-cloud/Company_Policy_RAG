from app.config import POLICY_DIR


def load_policies():
    documents = []

    for file_path in POLICY_DIR.glob("*.md"):
        text = file_path.read_text(encoding="utf-8")

        documents.append({
            "doc_id": file_path.stem,
            "content": text
        })

    return documents
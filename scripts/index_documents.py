import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from app.services.rag_service import vector_store

INPUT_FILE = Path("data/processed_chunks.json")

def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            "Processed chunks not found. Run: python scripts/chunk_articles.py"
        )

    chunks = json.loads(INPUT_FILE.read_text(encoding="utf-8"))
    if not chunks:
        raise ValueError("No chunks to index.")

    ids, documents, metadatas = [], [], []
    for chunk in chunks:
        md = chunk["metadata"]
        ids.append(f"{md['article_id']}-{md['chunk_index']}")
        documents.append(chunk["content"])
        metadatas.append({
            key: value for key, value in md.items()
            if value is not None and isinstance(value, (str, int, float, bool))
        })

    batch_size = 64
    for start in range(0, len(documents), batch_size):
        end = min(start + batch_size, len(documents))
        vector_store.add_texts(
            texts=documents[start:end],
            metadatas=metadatas[start:end],
            ids=ids[start:end]
        )
        print(f"Indexed {end}/{len(documents)} chunks")

    print(f"Indexing complete. Collection count: {vector_store._collection.count()}")

if __name__ == "__main__":
    main()

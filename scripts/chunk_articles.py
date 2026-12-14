
import json
from pathlib import Path
from collections import Counter

from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter
)

# =========================================================
# CONFIGURATION
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

METADATA_FILE = PROJECT_ROOT / "data" / "help_articles" / "metadata.json"
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed_chunks.json"

CHUNK_SIZE = 600
CHUNK_OVERLAP = 80

# =========================================================
# VALIDATION
# =========================================================

REQUIRED_FIELDS = [
    "article_id",
    "title",
    "category",
    "url",
    "file_path"
]


def validate_article(article):
    missing = [
        field for field in REQUIRED_FIELDS
        if not article.get(field)
    ]

    if missing:
        raise ValueError(
            f"Article is missing required fields: {missing}"
        )


# =========================================================
# TEXT SPLITTERS
# =========================================================

header_splitter = MarkdownHeaderTextSplitter(
    headers_to_split_on=[
        ("#", "title"),
        ("##", "section"),
        ("###", "subsection")
    ],
    strip_headers=False
)

text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
    encoding_name="cl100k_base",
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
    separators=["\n\n", "\n", ". ", " ", ""]
)


# =========================================================
# PROCESS ARTICLES
# =========================================================

def process_articles():

    if not METADATA_FILE.exists():
        raise FileNotFoundError(
            f"Metadata file not found: {METADATA_FILE}"
        )

    with open(METADATA_FILE, "r", encoding="utf-8") as file:
        articles = json.load(file)

    if not isinstance(articles, list):
        raise ValueError("metadata.json must contain a JSON array.")

    all_chunks = []
    article_stats = []

    for article in articles:

        validate_article(article)

        article_id = article["article_id"]

        file_path = Path(article["file_path"])

        # Support paths relative to the project root
        if not file_path.is_absolute():
            file_path = PROJECT_ROOT / file_path

        if not file_path.exists():
            print(f"[SKIPPED] Missing article: {file_path}")
            continue

        content = file_path.read_text(encoding="utf-8")

        if not content.strip():
            print(f"[SKIPPED] Empty article: {article_id}")
            continue

        print(f"\nProcessing: {article['title']}")

        sections = header_splitter.split_text(content)

        # IMPORTANT:
        # Initialize once per article, not once per section.
        article_chunk_index = 0

        for section_document in sections:

            section_name = section_document.metadata.get(
                "section", "General"
            )

            subsection_name = section_document.metadata.get(
                "subsection"
            )

            chunks = text_splitter.split_documents(
                [section_document]
            )

            for chunk in chunks:

                chunk_content = chunk.page_content.strip()

                if not chunk_content:
                    continue

                metadata = {
                    "article_id": article_id,
                    "title": article["title"],
                    "category": article["category"],
                    "url": article["url"],
                    "updated_at": article.get("updated_at", ""),
                    "section": section_name,
                    "chunk_index": article_chunk_index
                }

                if subsection_name:
                    metadata["subsection"] = subsection_name

                all_chunks.append({
                    "content": chunk_content,
                    "metadata": metadata
                })

                article_chunk_index += 1

        article_stats.append({
            "article_id": article_id,
            "title": article["title"],
            "chunks": article_chunk_index
        })

        print(f"Generated chunks: {article_chunk_index}")

    # =====================================================
    # CHECK DUPLICATE CHUNK IDS
    # =====================================================

    chunk_ids = [
        f"{chunk['metadata']['article_id']}-"
        f"{chunk['metadata']['chunk_index']}"
        for chunk in all_chunks
    ]

    id_counts = Counter(chunk_ids)

    duplicates = [
        chunk_id
        for chunk_id, count in id_counts.items()
        if count > 1
    ]

    if duplicates:
        raise ValueError(
            f"Duplicate chunk IDs detected: {duplicates[:20]}"
        )

    # =====================================================
    # SAVE PROCESSED CHUNKS
    # =====================================================

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            all_chunks,
            file,
            indent=4,
            ensure_ascii=False
        )

    # =====================================================
    # SUMMARY
    # =====================================================

    print("\n" + "=" * 50)
    print("DOCUMENT PROCESSING SUMMARY")
    print("=" * 50)

    print(f"Total articles in metadata: {len(articles)}")
    print(f"Successfully processed: {len(article_stats)}")
    print(f"Total chunks generated: {len(all_chunks)}")
    print(f"Unique chunk IDs: {len(set(chunk_ids))}")
    print(f"Duplicate IDs: {len(duplicates)}")

    print("\nArticle breakdown:")

    for stat in article_stats:
        print(
            f"{stat['article_id']} | "
            f"{stat['title']} | "
            f"{stat['chunks']} chunks"
        )

    print(f"\nSaved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    process_articles()

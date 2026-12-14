import json
from pathlib import Path

ARTICLES_DIR = Path("data/help_articles")
METADATA_FILE = ARTICLES_DIR / "metadata.json"
OUTPUT_JSONL = Path("data/help_center_chunks.jsonl")


def chunk_markdown_articles() -> None:
    metadata_list = json.loads(METADATA_FILE.read_text(encoding="utf-8"))
    chunks = []

    for meta in metadata_list:
        md_path = Path(meta["file_path"])
        lines = md_path.read_text(encoding="utf-8").splitlines()

        current_heading = "Overview"
        current_lines = []

        for line in lines:
            if line.startswith("# "):
                continue  # Title is already stored in metadata
            elif line.startswith("## "):
                if current_lines:
                    chunks.append({
                        "article_id": meta["article_id"],
                        "article_title": meta["title"],
                        "article_url": meta["url"],
                        "last_updated_date": meta["updated_at"],
                        "section_heading": current_heading,
                        "content": "\n".join(current_lines).strip(),
                    })
                    current_lines = []
                current_heading = line[3:].strip()
            else:
                if line.strip():
                    current_lines.append(line.strip())

        if current_lines:
            chunks.append({
                "article_id": meta["article_id"],
                "article_title": meta["title"],
                "article_url": meta["url"],
                "last_updated_date": meta["updated_at"],
                "section_heading": current_heading,
                "content": "\n".join(current_lines).strip(),
            })

    with OUTPUT_JSONL.open("w", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print(
        f"Chunked {len(metadata_list)} articles into {len(chunks)} sections ->"
        f" {OUTPUT_JSONL}"
    )


if __name__ == "__main__":
    chunk_markdown_articles()
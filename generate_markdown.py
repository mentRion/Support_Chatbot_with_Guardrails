from collections import OrderedDict
import json
from pathlib import Path
import re


def normalize_text(text: str) -> str:
  """Normalize whitespace and casing for reliable duplicate detection."""
  return re.sub(r"\s+", " ", text).strip().lower()


def slugify(text: str) -> str:
  """Create a clean, filesystem-safe filename from an article title."""
  text = text.lower().strip()
  text = re.sub(r"[^\w\s-]", "", text)
  text = re.sub(r"[\s_-]+", "-", text)
  return text.strip("-")[:80]


def generate_markdown_and_chunks(
    input_path: Path,
    markdown_dir: Path,
    chunks_output_path: Path,
    default_category: str = "General",
):
  if not input_path.exists():
    raise FileNotFoundError(
        f"Could not find input file at: {input_path}\n"
        f"Please place 'zendesk_articles.jsonl' inside: {input_path.parent}"
    )

  markdown_dir.mkdir(parents=True, exist_ok=True)
  articles = OrderedDict()

  with open(input_path, "r", encoding="utf-8") as f:
    for line_num, line in enumerate(f, 1):
      line = line.strip()
      if not line:
        continue

      # Strip any leading tags if present
      line = re.sub(r"^\'", "", line).strip()
      if not line:
        continue

      try:
        record = json.loads(line)
      except json.JSONDecodeError as e:
        print(f"Skipping line {line_num} due to JSON error: {e}")
        continue

      art_id = record["article_id"].strip()
      heading = record.get("section_heading", "Overview").strip()
      body = record.get("content", "").strip()

      if not body:
        continue

      if art_id not in articles:
        articles[art_id] = {
            "article_id": art_id,
            "title": record["article_title"].strip(),
            "category": record.get(
                "category", record.get("section_name", default_category)
            ).strip(),
            "url": record["article_url"].strip(),
            "updated_at": record["last_updated_date"].strip(),
            "sections": OrderedDict(),
            "seen_bodies": set(),
            "seen_headings": set(),
        }

      article = articles[art_id]
      norm_body = normalize_text(body)
      norm_heading = normalize_text(heading)

      # Skip duplicate content blocks
      if norm_body in article["seen_bodies"]:
        continue

      # Merge if heading already exists under the same article
      if norm_heading in article["seen_headings"]:
        for existing_heading in article["sections"]:
          if normalize_text(existing_heading) == norm_heading:
            article["sections"][existing_heading] += f"\n\n{body}"
            article["seen_bodies"].add(norm_body)
            break
      else:
        article["sections"][heading] = body
        article["seen_headings"].add(norm_heading)
        article["seen_bodies"].add(norm_body)

  processed_chunks = []

  for art_id, data in articles.items():
    slug = slugify(data["title"])
    md_filename = f"{art_id}_{slug}.md"
    md_filepath = markdown_dir / md_filename

    safe_title = data["title"].replace('"', '\\"')
    safe_category = data["category"].replace('"', '\\"')

    # 1. Build individual Markdown file with YAML frontmatter
    md_lines = [
        "---",
        f'article_id: "{data["article_id"]}"',
        f'title: "{safe_title}"',
        f'category: "{safe_category}"',
        f'url: "{data["url"]}"',
        f'updated_at: "{data["updated_at"]}"',
        "---",
        "",
        f"# {data['title']}",
        "",
    ]

    for chunk_index, (section_heading, section_body) in enumerate(
        data["sections"].items()
    ):
      md_lines.append(f"## {section_heading}")
      md_lines.append("")
      md_lines.append(section_body)
      md_lines.append("")

      # 2. Also build chunk entry with unique sequential chunk_index
      if chunk_index == 0:
        formatted_content = (
            f"# {data['title']}  \n## {section_heading}\n{section_body}"
        )
      else:
        formatted_content = f"## {section_heading}\n{section_body}"

      processed_chunks.append({
          "content": formatted_content,
          "metadata": {
              "article_id": data["article_id"],
              "title": data["title"],
              "category": data["category"],
              "url": data["url"],
              "updated_at": data["updated_at"],
              "section": section_heading,
              "chunk_index": chunk_index,
              "source_file": md_filename,
          },
      })

    with open(md_filepath, "w", encoding="utf-8") as md_out:
      md_out.write("\n".join(md_lines).strip() + "\n")

  with open(chunks_output_path, "w", encoding="utf-8") as json_out:
    json.dump(processed_chunks, json_out, indent=4, ensure_ascii=False)

  print(
      f"Done! Created {len(articles)} Markdown files in:\n  {markdown_dir}\n"
      f"And saved {len(processed_chunks)} chunks to:\n  {chunks_output_path}"
  )


if __name__ == "__main__":
  BASE_DIR = Path(__file__).resolve().parent
  generate_markdown_and_chunks(
      input_path=BASE_DIR / "help_center_articles.jsonl",
      markdown_dir=BASE_DIR / "zendesk_markdown",
      chunks_output_path=BASE_DIR / "processed_chunks.json",
  )
from collections import OrderedDict
import json
from pathlib import Path
import re


def process_zendesk_to_chunks(
    input_path: Path,
    output_path: Path,
    default_category: str = "General",
):
  if not input_path.exists():
    raise FileNotFoundError(
        f"Could not find input file at: {input_path}\n"
        f"Please place 'zendesk_articles.jsonl' inside: {input_path.parent}"
    )

  articles = OrderedDict()

  with open(input_path, "r", encoding="utf-8") as f:
    for line_num, line in enumerate(f, 1):
      line = line.strip()
      if not line:
        continue

      # Strip any leading tags if present in raw text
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
        }

      existing_sections = articles[art_id]["sections"]

      # Deduplicate identical section bodies across sources
      is_duplicate_content = any(
          body == existing_text for existing_text in existing_sections.values()
      )

      if not is_duplicate_content:
        if heading not in existing_sections:
          existing_sections[heading] = body
        elif body not in existing_sections[heading]:
          existing_sections[heading] += f"\n\n{body}"

  processed_chunks = []

  for art_id, data in articles.items():
    for chunk_index, (section_heading, section_body) in enumerate(
        data["sections"].items()
    ):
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
          },
      })

  with open(output_path, "w", encoding="utf-8") as out:
    json.dump(processed_chunks, out, indent=4, ensure_ascii=False)

  print(
      f"Success! Generated {len(processed_chunks)} chunks across"
      f" {len(articles)} articles into:\n{output_path}"
  )


if __name__ == "__main__":
  BASE_DIR = Path(__file__).resolve().parent
  input_file = BASE_DIR / "help_center_articles.jsonl"
  output_file = BASE_DIR / "processed_chunks.json"

  process_zendesk_to_chunks(input_path=input_file, output_path=output_file)
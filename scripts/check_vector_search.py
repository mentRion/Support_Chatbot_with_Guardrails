
import sys
from pathlib import Path

# Make the project root importable when this script is run directly.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.services.vector_store import search_with_scores

def main():
    query = "How do I reset my password?"
    results = search_with_scores(query, k=5)
    print("\\nRelevant help articles:\\n")
    for index, (document, distance) in enumerate(results, start=1):
        metadata = document.metadata or {}
        print(f"Result {index} | distance={float(distance):.4f}")
        print(f"Article: {metadata.get('title', 'Unknown')}")
        print(f"Section: {metadata.get('section', 'Unknown')}")
        print(f"URL: {metadata.get('url', 'Unknown')}")
        print(document.page_content)
        print("-" * 60)

if __name__ == "__main__":
    main()

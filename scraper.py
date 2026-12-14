import hashlib
import json
from pathlib import Path
import re
import time
from urllib.parse import urljoin, urlparse
import zipfile

from bs4 import BeautifulSoup
from markdownify import markdownify as md
import requests


class MultiSiteHelpCenterScraper:

  def __init__(
      self,
      seed_urls: list[str],
      output_dir: str = "help_articles",
      zip_filename: str = "help_articles.zip",
      max_articles_per_site: int = 50,
      delay: float = 0.5,
  ):
    self.seed_urls = [u.rstrip("/") for u in seed_urls]
    self.output_dir = Path(output_dir)
    self.zip_filename = Path(zip_filename)
    self.max_articles_per_site = max_articles_per_site
    self.delay = delay
    self.used_filenames = set()

    self.session = requests.Session()
    self.session.headers.update({
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/131.0.0.0 Safari/537.36"
        )
    })

  def discover_urls_for_seed(self, seed_url: str) -> list[str]:
    """Discover article URLs for a single seed URL via sitemap or scoped crawling."""
    parsed_seed = urlparse(seed_url)
    domain = parsed_seed.netloc
    base_prefix = seed_url
    discovered = []
    seen = set()

    # 1. Try domain-level or path-level sitemap.xml
    sitemap_candidates = [
        f"{seed_url}/sitemap.xml",
        f"{parsed_seed.scheme}://{domain}/sitemap.xml",
    ]
    for sitemap_url in sitemap_candidates:
      try:
        resp = self.session.get(sitemap_url, timeout=15)
        if resp.status_code == 200 and "<loc>" in resp.text:
          soup = BeautifulSoup(resp.text, "html.parser")
          for loc in soup.find_all("loc"):
            link = loc.get_text(strip=True).rstrip("/")
            if (
                link.startswith(base_prefix)
                and self._is_article_url(link)
                and link not in seen
            ):
              seen.add(link)
              discovered.append(link)
              if len(discovered) >= self.max_articles_per_site:
                print(
                    f"[{domain}] Found {len(discovered)} articles via sitemap"
                )
                return discovered
          if discovered:
            print(f"[{domain}] Found {len(discovered)} articles via sitemap")
            return discovered
      except requests.RequestException:
        continue

    # 2. Fallback: Crawl links scoped strictly under seed_url
    print(f"[{domain}] Crawling links starting from {seed_url}...")
    queue = [seed_url]
    visited_pages = set()

    while queue and len(discovered) < self.max_articles_per_site:
      current_url = queue.pop(0)
      if current_url in visited_pages:
        continue
      visited_pages.add(current_url)

      try:
        resp = self.session.get(current_url, timeout=15)
        resp.raise_for_status()
      except requests.RequestException as e:
        print(f"  Skipping {current_url}: {e}")
        continue

      soup = BeautifulSoup(resp.content, "html.parser")
      for a_tag in soup.find_all("a", href=True):
        full_url = urljoin(current_url, a_tag["href"]).split("#")[0].split("?")[0].rstrip("/")
        if urlparse(full_url).netloc != domain:
          continue
        if not full_url.startswith(base_prefix):
          continue

        if full_url not in visited_pages:
          queue.append(full_url)

        if self._is_article_url(full_url) and full_url not in seen:
          seen.add(full_url)
          discovered.append(full_url)
          if len(discovered) >= self.max_articles_per_site:
            break

      time.sleep(self.delay)

    print(f"[{domain}] Discovered {len(discovered)} article URLs")
    return discovered

  def _is_article_url(self, url: str) -> bool:
    """Filter out root/index pages and static assets."""
    parsed = urlparse(url)
    path = parsed.path.strip("/")
    segments = [s for s in path.split("/") if s]

    # Require deeper paths (e.g., /en/articles/123-slug or /en/manual/section/page)
    if len(segments) < 3:
      return False

    if any(
        path.lower().endswith(ext)
        for ext in (".png", ".jpg", ".jpeg", ".gif", ".pdf", ".xml", ".css", ".js", ".zip")
    ):
      return False
    return True

  def _unique_slug_from_url(self, url: str) -> str:
    """Create a clean, collision-free .md filename across multiple websites."""
    path = urlparse(url).path.rstrip("/")
    last_segment = path.split("/")[-1]
    cleaned = re.sub(r"^\d+-", "", last_segment)
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "-", cleaned).strip("-").lower()
    base_name = cleaned or "article"

    candidate = f"{base_name}.md"
    if candidate in self.used_filenames:
      short_hash = hashlib.md5(url.encode("utf-8")).hexdigest()[:6]
      candidate = f"{base_name}-{short_hash}.md"

    self.used_filenames.add(candidate)
    return candidate

  def scrape_article(self, url: str, index: int) -> dict | None:
    """Fetch a single article page, extract clean Markdown and metadata."""
    try:
      resp = self.session.get(url, timeout=15)
      resp.raise_for_status()
    except requests.RequestException as e:
      print(f"Error scraping {url}: {e}")
      return None

    soup = BeautifulSoup(resp.content, "html.parser")

    for tag in soup(
        ["script", "style", "nav", "footer", "header", "aside", "noscript"]
    ):
      tag.decompose()

    title_el = soup.find("h1")
    title = (
        title_el.get_text(strip=True)
        if title_el
        else (soup.title.string.strip() if soup.title else "Untitled")
    )

    # Skip empty or error pages
    if not title or title.lower() in {"untitled", "404", "page not found", "access denied"}:
      return None

    category = "General"
    breadcrumb = soup.select_one(
        "nav.breadcrumbs li:nth-last-child(2), .breadcrumb a:last-of-type,"
        " [aria-label='breadcrumb'] li:nth-last-child(2)"
    )
    if breadcrumb:
      category = breadcrumb.get_text(strip=True)

    updated_at = ""
    time_el = soup.find("time")
    if time_el:
      updated_at = (
          time_el.get("datetime") or time_el.get_text(strip=True)
      )[:10]

    article_container = (
        soup.select_one(
            ".article-body, .article-content, [itemprop='articleBody']"
        )
        or soup.find("article")
        or soup.find("main")
        or soup.body
    )

    if not article_container:
      return None

    raw_md = md(
        str(article_container),
        heading_style="ATX",
        bullets="-",
        strip=["img", "svg"],
    )

    clean_body = re.sub(r"\n{3,}", "\n\n", raw_md).strip()
    if len(clean_body) < 120:
      return None

    if not clean_body.startswith(f"# {title}"):
      markdown_text = f"# {title}\n\n{clean_body}\n"
    else:
      markdown_text = f"{clean_body}\n"

    sections = [
        h.strip() for h in re.findall(r"^##\s+(.+)$", markdown_text, re.M)
    ]
    filename = self._unique_slug_from_url(url)
    article_id = f"KB-{index:03d}"

    return {
        "filename": filename,
        "markdown": markdown_text,
        "metadata": {
            "article_id": article_id,
            "title": title,
            "category": category,
            "url": url,
            "updated_at": updated_at,
            "file_path": f"data/{self.output_dir.name}/{filename}",
            "sections": sections,
        },
    }

  def run(self):
    """Discover URLs across all seed sites, scrape them, and build help_articles.zip."""
    self.output_dir.mkdir(parents=True, exist_ok=True)

    all_urls = []
    for seed in self.seed_urls:
      all_urls.extend(self.discover_urls_for_seed(seed))

    print(f"\nTotal discovered articles across all sources: {len(all_urls)}")
    metadata_records = []
    saved_count = 0

    for url in all_urls:
      result = self.scrape_article(url, index=saved_count + 1)
      if not result:
        continue

      saved_count += 1
      md_path = self.output_dir / result["filename"]
      md_path.write_text(result["markdown"], encoding="utf-8")
      metadata_records.append(result["metadata"])

      print(f"[{saved_count}/{len(all_urls)}] Saved {md_path}")
      time.sleep(self.delay)

    metadata_path = self.output_dir / "metadata.json"
    metadata_path.write_text(
        json.dumps(metadata_records, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    with zipfile.ZipFile(
        self.zip_filename, "w", compression=zipfile.ZIP_DEFLATED
    ) as zf:
      zf.writestr(f"{self.output_dir.name}/", "")
      for file_path in sorted(self.output_dir.iterdir()):
        if file_path.is_file():
          zf.write(file_path, arcname=f"{self.output_dir.name}/{file_path.name}")

    print(
        f"\nDone! Packaged {len(metadata_records)} articles + metadata.json"
        f" into '{self.zip_filename}'."
    )


if __name__ == "__main__":
  # Provide category/section hub URLs instead of individual article URLs;
  # the crawler will automatically discover and scrape all articles under each hub.
  seed_hubs = [

    # A support for Social Media Platforms, Developer & Code, E-Commerce & Payments, Communication & Collaboration, Productivity & Project Management, Cloud Storage & Design, Media & Consumer Apps

    # Social Media Platforms
    "https://help.instagram.com",
    "https://www.facebook.com/help",
    "https://support.tiktok.com/en",
    "https://help.x.com/en",
    "https://www.linkedin.com/help/linkedin",
    "https://support.reddithelp.com/hc/en-us",
    "https://help.snapchat.com/hc/en-us",
    "https://help.pinterest.com/en",
    "https://support.google.com/youtube",

    # Developer & Code
    "https://docs.github.com/en/authentication",
    "https://docs.github.com/en/account-and-profile",
    "https://docs.github.com/en/billing",
    "https://docs.gitlab.com/ee/user",

    # E-Commerce & Payments
    "https://help.shopify.com/en/manual/orders",
    "https://help.shopify.com/en/manual/shipping",
    "https://help.shopify.com/en/manual/your-account",
    "https://support.stripe.com/questions",

    # Communication & Collaboration
    "https://slack.com/help/categories",
    "https://support.discord.com/hc/en-us",
    "https://support.zoom.com/hc/en",
    "https://www.intercom.com/help/en/collections",

    # Productivity & Project Management
    "https://www.notion.com/help",
    "https://support.atlassian.com/jira-software-cloud",
    "https://support.atlassian.com/trello",
    "https://help.asana.com/s/topic",

    # Cloud Storage & Design
    "https://help.dropbox.com/accounts-billing",
    "https://help.dropbox.com/security",
    "https://help.figma.com/hc/en-us",
    "https://www.canva.com/help",

    # Media & Consumer Apps
    "https://support.spotify.com/us/article",
    "https://help.netflix.com/en",
    "https://www.airbnb.com/help",
]

  scraper = MultiSiteHelpCenterScraper(
      seed_urls=seed_hubs,
      output_dir="help_articles",
      zip_filename="help_articles.zip",
      max_articles_per_site=25,  # Adjust up or down (25 * 6 hubs = up to 150 articles)
      delay=0.5,
  )
  scraper.run()
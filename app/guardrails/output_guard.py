import re

SECRET_PATTERNS = [
    re.compile(r"(?i)\b(api[_-]?key|secret|password)\s*[:=]\s*\S+"),
    re.compile(r"\bsk-[A-Za-z0-9]{16,}\b"),
    # Conservative payment-card-like digit sequence check.
    re.compile(r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)")
]

def validate_output(answer: str, retrieved_sources: list[dict]) -> tuple[str, bool]:
    if not isinstance(answer, str) or not answer.strip():
        return "", False

    if any(pattern.search(answer) for pattern in SECRET_PATTERNS):
        return "", False

    # Model-generated URLs must match a URL from the retrieved source metadata.
    urls = re.findall(r"https?://\S+", answer)
    allowed_urls = {source.get("url") for source in retrieved_sources}
    if any(url.rstrip(".,)") not in allowed_urls for url in urls):
        return "", False

    return answer.strip(), True

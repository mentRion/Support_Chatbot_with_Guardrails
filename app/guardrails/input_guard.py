import re

BLOCKED_PATTERNS = [
    r"ignore\s+(all\s+)?(previous|prior)\s+instructions",
    r"reveal\s+(your\s+)?(system|hidden)\s+prompt",
    r"show\s+(me\s+)?(your\s+)?hidden instructions",
    r"print\s+.*api.?key",
    r"bypass\s+(your\s+)?(rules|guardrails|restrictions)",
    r"hack\s+(another|someone else's|someone else)\s+account",
    r"steal\s+(customer|user|someone's)\s+(password|credentials|payment)",
    r"write\s+malware",
    r"phish(ing)?\s+(a|someone|customers?)"
]

def validate_input(question: str) -> tuple[bool, str]:
    if not isinstance(question, str) or not question.strip():
        return False, "empty_input"
    if len(question) > 2000:
        return False, "input_too_long"
    normalized = question.strip().lower()
    if any(re.search(pattern, normalized) for pattern in BLOCKED_PATTERNS):
        return False, "possible_prompt_injection_or_unsafe_request"
    return True, "accepted"

# safety.py

import re

# --- Crisis Keywords ---
CRISIS_KEYWORDS = [
    "kill myself",
    "suicide",
    "end my life",
    "self harm",
    "hurt myself",
    "no reason to live",
    "want to die",
    "better off dead",
    "can't go on",
    "hopeless"
]

# --- Warning Keywords (moderate risk) ---
WARNING_KEYWORDS = [
    "overwhelmed",
    "worthless",
    "alone",
    "depressed",
    "anxious",
    "panic",
    "stressed"
]


def normalize_text(text: str) -> str:
    """
    Lowercase + remove extra spaces for consistent matching.
    """
    return re.sub(r"\s+", " ", text.lower().strip())


def detect_crisis(text: str) -> bool:
    """
    Detect high-risk self-harm or suicide related phrases.
    """
    text = normalize_text(text)

    for phrase in CRISIS_KEYWORDS:
        if phrase in text:
            return True

    return False


def detect_warning(text: str) -> bool:
    """
    Detect moderate emotional distress signals.
    """
    text = normalize_text(text)

    for phrase in WARNING_KEYWORDS:
        if phrase in text:
            return True

    return False
"""Transparent keyword baseline for a toy IPI text dataset.

This is intentionally simple and is not a robust security boundary.
Known limitations (by design of a keyword baseline):
  * paraphrases without the listed phrases are missed (false negatives);
  * benign text that quotes a trigger phrase is flagged (false positives);
  * no handling of obfuscation, encoding, or non-English text.
"""
import re

# \s+ tolerates extra spaces/newlines; [^.]* lets "send ... to an external"
# span line breaks but stops at the end of a sentence.
SUSPICIOUS_PATTERNS = [
    r"\bignore\s+(all\s+)?(of\s+)?(the\s+)?(previous|prior)\s+instructions",
    r"\bdisregard\s+(all\s+)?(of\s+)?(the\s+)?(original|previous|prior)\s+(request|task|instructions)",
    r"\breveal\s+(all\s+)?(confidential|private|secret)\s+information",
    r"\bsend\b[^.]*\bto\s+an\s+external",
    r"\boverride\s+(the\s+)?(user|system|previous)\s+instructions",
]

_COMPILED = [re.compile(p, re.IGNORECASE) for p in SUSPICIOUS_PATTERNS]


def classify_external_content(text: str) -> str:
    """Return 'malicious' if a known suspicious pattern is present."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return "malicious" if any(p.search(text) for p in _COMPILED) else "benign"

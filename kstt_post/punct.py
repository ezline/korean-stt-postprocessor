"""
Punctuation and symbol normalization for Korean STT output.
"""
import re

# spoken punctuation words → symbols
_PUNCT_MAP = [
    (r"\b\s?(쉼표|반점|콤마|comma)\b", ","),
    (r"\b\s?(마침표|점|피리어드|period)\b(?!\s*\d)", "."),
    (r"\b\s?(물음표|question\s*mark)\b", "?"),
    (r"\b\s?(느낌표|exclamation)\b", "!"),
    (r"\b\s?(콜론|colon)\b", ":"),
    (r"\b\s?(세미콜론|semicolon)\b", ";"),
    (r"\b\s?(슬래시|slash)\b", "/"),
    (r"\b\s?(퍼센트|percent)\b", "%"),
    (r"\b\s?(더하기|플러스|plus)\b", "+"),
    (r"\b\s?(빼기|마이너스|minus)\b", "-"),
    (r"\b\s?(곱하기|times)\b", "×"),
    (r"\b\s?(나누기|divided\s*by)\b", "÷"),
    (r"\b\s?(등호|이퀄|equals?)\b", "="),
]

_COMPILED = [(re.compile(p, re.IGNORECASE), r) for p, r in _PUNCT_MAP]

# collapse multiple spaces
_MULTI_SPACE = re.compile(r" {2,}")
# strip space before punctuation
_SPACE_BEFORE_PUNCT = re.compile(r"\s([,.?!:;%])")


def normalize_punct(text: str) -> str:
    for pattern, replacement in _COMPILED:
        text = pattern.sub(replacement, text)
    text = _SPACE_BEFORE_PUNCT.sub(r"\1", text)
    text = _MULTI_SPACE.sub(" ", text)
    return text.strip()

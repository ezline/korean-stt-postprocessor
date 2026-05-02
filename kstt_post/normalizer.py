"""
Main interface for Korean STT post-processing.

Usage:
    from kstt_post import Normalizer

    n = Normalizer()
    n("삼백이십일 명이 참석했습니다.")
    # → "321 명이 참석했습니다."
"""
from .num_converter import convert_sino, convert_native, convert_decimal
from .punct import normalize_punct


class Normalizer:
    def __init__(self, numbers: bool = True, punctuation: bool = True):
        self.numbers = numbers
        self.punctuation = punctuation

    def __call__(self, text: str) -> str:
        if not isinstance(text, str):
            raise TypeError(f"Expected str, got {type(text).__name__}")
        if self.numbers:
            text = convert_decimal(text)
            text = convert_sino(text)
            text = convert_native(text)
        if self.punctuation:
            text = normalize_punct(text)
        return text

    def batch(self, texts: list) -> list:
        return [self(t) for t in texts]

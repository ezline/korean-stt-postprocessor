"""
Korean number word → digit conversion.

Handles:
  - Sino-Korean (한자음):  삼백이십일 → 321
  - Native Korean:         스물다섯   → 25
  - Mixed decimal:         영 점 오   → 0.5
"""
import re

SINO_DIGIT = {
    "영": 0, "공": 0,
    "일": 1, "이": 2, "삼": 3, "사": 4, "오": 5,
    "육": 6, "칠": 7, "팔": 8, "구": 9,
}
SINO_UNIT = {"십": 10, "백": 100, "천": 1_000, "만": 10_000, "억": 100_000_000}

_DIGITS = "영공일이삼사오육칠팔구"
_UNITS  = "십백천만억"

# Only convert when a unit character (십,백,천,만,억) is present.
# This prevents false-positives on common words like "이미", "사람", "오늘".
_SINO_PATTERN = re.compile(
    rf"[{_DIGITS}]*[{_UNITS}][{_DIGITS}{_UNITS}]*"
    rf"|(?<![가-힣])([영공])(?![가-힣])"   # standalone 영/공
)


def _parse_sino(text: str) -> int:
    result, current, i = 0, 0, 0
    chars = list(text)
    while i < len(chars):
        ch = chars[i]
        if ch in SINO_DIGIT:
            current = SINO_DIGIT[ch]
        elif ch in SINO_UNIT:
            unit = SINO_UNIT[ch]
            if unit >= 10_000:
                result = (result + (current if current else 1)) * unit
                current = 0
            else:
                result += (current if current else 1) * unit
                current = 0
        i += 1
    return result + current


def convert_sino(text: str) -> str:
    def _replace(m):
        raw = m.group()
        try:
            val = _parse_sino(raw)
            return str(val)
        except Exception:
            return raw
    return _SINO_PATTERN.sub(_replace, text)


# ── Native Korean (고유어) ────────────────────────────────────────────────────

_NATIVE_TENS = {
    "열": 10, "스물": 20, "서른": 30, "마흔": 40, "쉰": 50,
    "예순": 60, "일흔": 70, "여든": 80, "아흔": 90,
}
_NATIVE_ONES = {
    "하나": 1, "둘": 2, "셋": 3, "넷": 4, "다섯": 5,
    "여섯": 6, "일곱": 7, "여덟": 8, "아홉": 9,
}
_COUNTERS = "개|명|번|살|잔|마리|켤레|그루|장|대|권|병|벌|채|쌍|줄|칸|판|팀|층|호|평|배|곱"

_NATIVE_TENS_PAT = "|".join(sorted(_NATIVE_TENS, key=len, reverse=True))
_NATIVE_ONES_PAT = "|".join(sorted(_NATIVE_ONES, key=len, reverse=True))
_NATIVE_PATTERN = re.compile(
    rf"(?P<tens>{_NATIVE_TENS_PAT})?(?P<ones>{_NATIVE_ONES_PAT})?"
    rf"(?=\s*(?:{_COUNTERS}))"
)


def convert_native(text: str) -> str:
    def _replace(m):
        tens = _NATIVE_TENS.get(m.group("tens") or "", 0)
        ones = _NATIVE_ONES.get(m.group("ones") or "", 0)
        val = tens + ones
        return str(val) if val else m.group()
    return _NATIVE_PATTERN.sub(_replace, text)


# ── Decimal ───────────────────────────────────────────────────────────────────

_SINO_LEFT  = rf"(?:\d+|[{_DIGITS}{_UNITS}]+)"
_SINO_RIGHT = rf"(?:\d+|[{_DIGITS}]+)"
_DECIMAL_PATTERN = re.compile(rf"({_SINO_LEFT})\s*점\s*({_SINO_RIGHT})")


def convert_decimal(text: str) -> str:
    def _replace(m):
        left_raw  = m.group(1)
        right_raw = m.group(2)
        left  = left_raw  if left_raw.isdigit()  else str(_parse_sino(left_raw))
        # right: each character becomes its own digit
        right = ""
        for ch in right_raw:
            if ch.isdigit():
                right += ch
            elif ch in SINO_DIGIT:
                right += str(SINO_DIGIT[ch])
        return f"{left}.{right}" if right else m.group()
    return _DECIMAL_PATTERN.sub(_replace, text)

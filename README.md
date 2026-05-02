# Korean STT Post-Processor

Rule-based text normalization for Korean Speech-to-Text output.  
Converts number words to digits and normalizes spoken punctuation — no external dependencies required.

---

## Features

| Input (STT output)         | Output (normalized)  |
|---|---|
| `삼백이십일 명이 왔다`       | `321 명이 왔다`       |
| `일만이천삼백사십오`          | `12345`              |
| `영 점 오`                  | `0.5`                |
| `삼 점 일사`                | `3.14`               |
| `스물다섯 개`               | `25 개`              |
| `오십 퍼센트`               | `50%`                |
| `사과 쉼표 배`              | `사과, 배`            |

**Safe by design** — only converts unambiguous patterns.  
Common Korean words like `이미`, `사람`, `오늘` are left untouched.

---

## Installation

No external packages needed. Pure Python 3.9+.

```bash
git clone https://github.com/ezline/korean-stt-postprocessor.git
cd korean-stt-postprocessor
```

---

## Usage

### Python API

```python
from kstt_post import Normalizer

n = Normalizer()
n("삼백이십일 명이 참석했습니다.")
# → "321 명이 참석했습니다."

n("영 점 오 퍼센트 감소했습니다.")
# → "0.5% 감소했습니다."

# batch
n.batch(["삼십", "이백오십만", "열두 개"])
# → ["30", "2500000", "12 개"]

# selective
n = Normalizer(numbers=True, punctuation=False)
```

### CLI

```bash
echo "삼십 명이 왔다 쉼표 맞죠" | python scripts/process.py
# → 30 명이 왔다, 맞죠

python scripts/process.py input.txt -o output.txt
```

---

## What It Handles

### Sino-Korean numbers (한자음)
Converts when a unit character (`십 백 천 만 억`) is present — prevents false positives on common words.

```
십 → 10,  이십 → 20,  삼백 → 300
이천이십오 → 2025,  일억 → 100000000
```

### Decimal numbers
```
영 점 오 → 0.5
삼 점 일사일오구 → 3.14159
```

### Native Korean numbers (고유어)
Converts only when followed by a counter word (`개 명 번 살 마리` …).

```
다섯 개 → 5 개
스물다섯 명 → 25 명
```

### Spoken punctuation
```
쉼표 / 반점 / comma → ,
마침표 / 점         → .
물음표              → ?
느낌표              → !
퍼센트 / percent    → %
```

---

## Project Structure

```
korean-stt-postprocessor/
├── kstt_post/
│   ├── normalizer.py      # main interface (Normalizer class)
│   ├── num_converter.py   # sino-Korean / native / decimal conversion
│   └── punct.py           # spoken punctuation → symbols
├── scripts/
│   └── process.py         # CLI
├── tests/
│   └── test_normalizer.py
└── requirements.txt       # no dependencies (stdlib only)
```

---

## Background

Korean STT systems output number words verbatim (`삼백이십일`) rather than digits (`321`).  
Post-processing this correctly requires handling Sino-Korean, native Korean, and decimal patterns — each with different conversion rules and edge cases.  
This library was built from experience processing large-scale Korean medical and call-center speech datasets.

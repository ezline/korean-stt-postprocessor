import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from kstt_post import Normalizer

n = Normalizer()


def test_sino_basic():
    assert n("삼백이십일") == "321"

def test_sino_large():
    assert n("일만이천삼백사십오") == "12345"

def test_sino_with_context():
    assert n("삼십 명이 왔다") == "30 명이 왔다"

def test_decimal_digit_left():
    assert n("영 점 오") == "0.5"

def test_decimal_sino_left():
    assert n("삼 점 일사") == "3.14"

def test_punct_comma():
    assert n("사과 쉼표 배") == "사과, 배"

def test_punct_percent():
    assert n("오십 퍼센트") == "50%"

def test_native_counter():
    assert n("다섯 명") == "5 명"
    assert n("스물다섯 개") == "25 개"

def test_no_false_positive_i():
    assert n("이미 도착했습니다") == "이미 도착했습니다"

def test_no_false_positive_sa():
    assert n("사람이 많다") == "사람이 많다"

def test_batch():
    results = n.batch(["삼십", "쉼표"])
    assert results[0] == "30"
    assert results[1] == ","


if __name__ == "__main__":
    tests = [v for k, v in list(globals().items()) if k.startswith("test_")]
    passed = failed = 0
    for t in tests:
        try:
            t()
            print(f"  PASS  {t.__name__}")
            passed += 1
        except AssertionError as e:
            result = n(t.__name__.replace("test_", ""))
            print(f"  FAIL  {t.__name__}")
            failed += 1
    print(f"\n{passed} passed, {failed} failed")

from src.module import date


def test_get_today():
    assert date.get_today() == "2026-12-13"

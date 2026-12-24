from src.module import currency


def test_int_to_str():
    assert currency.format_thousands_separator(100) == "100"

    assert currency.format_thousands_separator(1000) == "1,000"

    assert not currency.format_thousands_separator("100")

from src.module import date


def test_get_today():
    from datetime import date as datetimedate

    now = datetimedate.today()
    today = str(now.year) + "-" + str(now.month) + "-" + str(now.day)
    assert date.get_today() == today

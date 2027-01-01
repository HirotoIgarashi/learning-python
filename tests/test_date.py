from src.module import date


def test_get_today():
    from datetime import date as datetimedate

    now = datetimedate.today()

    if len(str(now.year)) == 4:
        year = str(now.year)
    else:
        year = str(now.year)

    if len(str(now.month)) == 1:
        month = "0" + str(now.month)
    else:
        month = str(now.month)

    if len(str(now.day)) == 1:
        day = "0" + str(now.day)
    else:
        day = str(now.day)
    today = year + "-" + month + "-" + day
    assert date.get_today() == today

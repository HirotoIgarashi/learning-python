from src import calculator


def test_add():

    assert calculator.add(1, 2) == 3


def test_substract():

    assert calculator.subtract(2, 1) == 1

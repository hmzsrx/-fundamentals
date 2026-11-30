import pytest
from day4.problem8 import to_number

def test_to_number_integer():
    assert to_number("123") == 123


def test_to_number_float():
    assert to_number("12.5") == 12.5


def test_to_number_invalid():
    with pytest.raises(ValueError):
        to_number("abc")
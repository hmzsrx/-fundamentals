import pytest
from day4.problem7 import parse_line

def test_parse_line_normal():
    assert parse_line("Ali,20,Pakistan") == ["Ali", "20", "Pakistan"]

def test_parse_line_edge():
    assert parse_line("") == [""]

def test_parse_line_wrong_input():
    with pytest.raises(AttributeError):
        parse_line(123)
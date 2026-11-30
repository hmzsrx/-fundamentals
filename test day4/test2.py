import pytest
from day4.problem2 import clean_text

def test_clean_text_normal():
    assert clean_text("Hello, WORLD!") == "hello world"

def test_clean_text_edge():
    assert clean_text("   HELLO!!!   WORLD???   ") == "hello world"

def test_clean_text_wrong_input():
    with pytest.raises(AttributeError):
        clean_text(123)


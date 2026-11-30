import pytest
from day4.problem6 import top_words

def test_top_words_normal():
    assert top_words("apple banana apple orange banana apple", 2) == [
        ("apple", 3),
        ("banana", 2)
    ]


def test_top_words_edge():
    assert top_words("hello hello", 0) == []

def test_top_words_wrong_input():
    with pytest.raises(AttributeError):
        top_words(123, 2)
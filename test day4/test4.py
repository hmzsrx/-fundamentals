import pytest
from day4.problem4 import capitalise_words

def test_capitalise_words_normal():
    assert capitalise_words("hello world") == "Hello World"

def test_capitalise_words_edge():
    assert capitalise_words("") == ""

def test_capitalise_words_wrong_input():
    with pytest.raises(AttributeError):
        capitalise_words(123)
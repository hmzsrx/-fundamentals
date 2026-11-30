import pytest
from day4.problem3 import is_palindrome

def test_is_palindrome_normal():
    assert is_palindrome("madam") == True

def test_is_palindrome_edge():
    assert is_palindrome("A man a plan a canal Panama") == True

def test_is_palindrome_wrong_input():
    with pytest.raises(AttributeError):
        is_palindrome(123)
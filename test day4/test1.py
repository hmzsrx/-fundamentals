import pytest
from day4.problem1 import greet 

def test_greet_normal():
    assert greet("Hamza") == "Message: Hello Hamza"


def test_greet_edge():
    assert greet("") == "Message: Hello "
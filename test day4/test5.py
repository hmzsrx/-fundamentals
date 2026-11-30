import pytest
from day4.problem5 import receipt_line

def test_receipt_line_normal():
    assert receipt_line("Apple", 2, 10) == "Apple X2 = 20.00"

def test_receipt_line_edge():
    assert receipt_line("Milk", 0, 50) == "Milk X0 = 0.00"

def test_receipt_line_wrong_input():
    with pytest.raises(ValueError):
        receipt_line("Apple", -2, 10)
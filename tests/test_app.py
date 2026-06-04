import pytest
from claude_practice_one.app import calculate_total


def test_calculate_total_success():
    # Test a standard calculation
    assert calculate_total(100, 0.05) == 105.00
    assert calculate_total(19.99, 0.10) == 21.99


def test_calculate_total_negative_values():
    # Test that the function raises an error for negative inputs
    with pytest.raises(ValueError):
        calculate_total(-10, 0.05)

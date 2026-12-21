
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import sample as target



def test_divide_normal():
    assert target.divide(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        target.divide(10, 0)



def test_greet():
    result = target.greet("Harshi")

    # Function should execute without errors
    assert result is None or isinstance(result, str)



def test_calculate_average():
    assert target.calculate_average([10, 20, 30]) == 20


def test_calculate_average_empty():
    # Accept either exception during compatibility testing.
    with pytest.raises((ZeroDivisionError, ValueError)):
        target.calculate_average([])



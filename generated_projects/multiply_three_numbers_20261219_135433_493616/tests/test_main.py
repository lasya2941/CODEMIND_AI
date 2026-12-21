import pytest
from main import multiply


def test_multiply():
    assert multiply(1, 2, 3) == 6


def test_multiply_zeros():
    assert multiply(0, 2, 3) == 0


def test_multiply_negatives():
    assert multiply(-1, 2, 3) == -6

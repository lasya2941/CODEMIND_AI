import pytest
from main import add_five_numbers


def test_add_five_numbers_success_integers():
    assert add_five_numbers([1, 2, 3, 4, 5]) == 15


def test_add_five_numbers_success_floats():
    assert add_five_numbers([1.5, 2.5, 3.0, 4.0, 5.0] ) == 16.0


def test_add_five_numbers_too_few():
    with pytest.raises(ValueError, match="Exactly 5 numbers must be provided."):
        add_five_numbers([1, 2, 3, 4])


def test_add_five_numbers_too_many():
    with pytest.raises(ValueError, match="Exactly 5 numbers must be provided."):
        add_five_numbers([1, 2, 3, 4, 5, 6])


def test_add_five_numbers_invalid_type_in_list():
    with pytest.raises(TypeError, match="All elements in the list must be integers or floats."):
        add_five_numbers([1, 2, 3, 4, "5"])


def test_add_five_numbers_invalid_input_type():
    with pytest.raises(TypeError, match="Input must be a list of numbers."):
        add_five_numbers("not a list")

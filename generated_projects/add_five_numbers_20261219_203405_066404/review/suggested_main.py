from typing import List, Union


def add_five_numbers(numbers: List[Union[int, float]]) -> Union[int, float]:
    """
    Takes a list of numbers and returns their sum.
    Ensures there are exactly 5 numbers provided.
    """
    if not isinstance(numbers, list):
        raise TypeError("Input must be a list of numbers.")

    if len(numbers) != 5:
        raise ValueError("Exactly 5 numbers must be provided.")

    for num in numbers:
        # Explicitly check that the element is an int or float, but NOT a bool,
        # since bool is a subclass of int in Python.
        if isinstance(num, bool) or not isinstance(num, (int, float)):
            raise TypeError("All elements in the list must be integers or floats.")

    return sum(numbers)


if __name__ == "__main__":
    sample_numbers = [1, 2, 3, 4, 5]
    try:
        result = add_five_numbers(sample_numbers)
        print(f"The sum of {sample_numbers} is: {result}")
    except (ValueError, TypeError) as e:
        print(f"Error: {e}")
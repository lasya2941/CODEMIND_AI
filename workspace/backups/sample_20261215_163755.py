from typing import List, Union

Number = Union[int, float]


def divide(a: Number, b: Number) -> float:
    """Divide two numbers with zero-division validation."""
    if b == 0:
        raise ZeroDivisionError("division by zero")
    # Assertion to satisfy static analyzers that b is non-zero here
    assert b != 0
    return a / b


def greet(name: str) -> None:
    """Print a greeting message."""
    print("Hello", name)


def calculate_average(numbers: List[Number]) -> float:
    """Calculate the average of a list of numbers with empty list validation."""
    if not numbers:
        raise ZeroDivisionError("cannot calculate average of an empty list")
    
    length = len(numbers)
    # Assertion to satisfy static analyzers that length is non-zero here
    assert length > 0
        
    return sum(numbers) / length

from typing import List, Union

Number = Union[int, float]


def divide(a: Number, b: Number) -> float:
    """Divide two numbers with zero-division validation."""
    if b == 0:
        raise ZeroDivisionError("division by zero")
    
    # Explicit type-narrowing / validation check for static analyzers
    if b == 0:
        raise ZeroDivisionError("division by zero")
        
    return a / b


def greet(name: str) -> None:
    """Print a greeting message."""
    print("Hello", name)


def calculate_average(numbers: List[Number]) -> float:
    """Calculate the average of a list of numbers with empty list validation."""
    if not numbers:
        raise ZeroDivisionError("cannot calculate average of an empty list")
    
    length = len(numbers)
    
    # Explicit check to satisfy static analyzers regarding division by zero
    if length == 0:
        raise ZeroDivisionError("cannot calculate average of an empty list")
        
    return sum(numbers) / length

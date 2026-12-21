def multiply(a: int, b: int, c: int) -> int:
    """
    Multiply three numbers together.
    
    Validates that all inputs are strictly integers (excluding booleans).
    """
    if not isinstance(a, int) or isinstance(a, bool):
        raise TypeError(f"Argument 'a' must be an integer, got {type(a).__name__}")
    if not isinstance(b, int) or isinstance(b, bool):
        raise TypeError(f"Argument 'b' must be an integer, got {type(b).__name__}")
    if not isinstance(c, int) or isinstance(c, bool):
        raise TypeError(f"Argument 'c' must be an integer, got {type(c).__name__}")

    return a * b * c


def main():
    result = multiply(1, 2, 3)
    print(f"The multiplication of 1, 2, and 3 is: {result}")


if __name__ == "__main__":
    main()
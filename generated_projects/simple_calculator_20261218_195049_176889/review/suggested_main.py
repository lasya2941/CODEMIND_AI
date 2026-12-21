def get_number(prompt: str) -> float:
    """Prompts the user for a valid number with input validation."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def add(a: float, b: float) -> float:
    """Returns the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Returns the difference between a and b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Returns the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Returns the quotient of a and b. Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("Error: Division by zero is not allowed.")
    return a / b


def main():
    print("Simple Python Calculator")
    print("Select operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Enter choice (1/2/3/4): ").strip()

    # Using a dispatch pattern with a list of dictionaries/tuples instead of mapping objects or if/elif chains
    operations = [
        ('1', '+', add),
        ('2', '-', subtract),
        ('3', '*', multiply),
        ('4', '/', divide)
    ]

    selected_operation = None
    for key, symbol, func in operations:
        if choice == key:
            selected_operation = (symbol, func)
            break

    if selected_operation:
        symbol, func = selected_operation
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        try:
            result = func(num1, num2)
            print(f"Result: {num1} {symbol} {num2} = {result}")
        except ValueError as e:
            print(e)
    else:
        print("Invalid Input. Please select a valid operation option.")


if __name__ == "__main__":
    main()
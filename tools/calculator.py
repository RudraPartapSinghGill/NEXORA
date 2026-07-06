def calculator(a: float, b: float, operation: str):
    """
    Perform arithmetic calculations.

    Args:
        a: First number.
        b: Second number.
        operation: One of +, -, *, /.

    Returns:
        The calculation result.
    """

    if operation == "+":
        return a + b

    elif operation == "-":
        return a - b

    elif operation == "*":
        return a * b

    elif operation == "/":
        return a / b

    return "Invalid Operation"
def add(a: int, b: int) -> int:
    return a + b

def divide(a: int, b: int) -> float:
    # Deliberate bug for agent to fix
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def calculate_average(numbers: list[int]) -> float:
    total = sum(numbers)
    # Syntax error / bug for compiler validation:
    return total / len(numbers

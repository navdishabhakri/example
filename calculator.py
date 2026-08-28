def add(a: int, b: int) -> int:
    return a + b

def calculate_average(numbers: list[int]) -> float:
    total = sum(numbers)
    return total / len(numbers)

def divide(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
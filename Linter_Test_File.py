
def hello(name: str) -> None:
    """Print a greeting message."""
    print(f"Hello {name}")
    print("Welcome")


def calculate(a: int, b: int) -> int:
    """Return the sum of two numbers."""
    result = a + b
    return result


hello("World")
print(calculate(5, 10))

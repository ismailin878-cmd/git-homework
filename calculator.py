"""Simple Calculator - Version 2.0 (Added Multiplication, Division & Menu)."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def main() -> None:
    print("=== Calculator v2.0 ===")
    print("Operations: +  -  *  /")
    op = input("Choose operation: ").strip()
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }
    if op not in operations:
        print("Invalid operation.")
        return

    try:
        result = operations[op](a, b)
        print(f"{a} {op} {b} = {result}")
    except ValueError as err:
        print(f"Error: {err}")


if __name__ == "__main__":
    main()

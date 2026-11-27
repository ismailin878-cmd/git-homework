"""Simple Calculator - Version 4.0 (Added Square Root on Secondary Branch)."""

import math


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


def power(a: float, b: float) -> float:
    return a ** b


def modulus(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot compute modulus by zero.")
    return a % b


def square_root(a: float) -> float:
    if a < 0:
        raise ValueError("Cannot compute square root of a negative number.")
    return math.sqrt(a)


def main() -> None:
    history: list[str] = []
    binary_ops = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
        "^": power,
        "%": modulus,
    }

    print("=== Calculator v4.0 ===")
    print("Operations: +  -  *  /  ^  %  sqrt  (type 'history' or 'exit')")

    while True:
        op = input("\nChoose operation (+, -, *, /, ^, %, sqrt, history, exit): ").strip().lower()
        if op == "exit":
            print("Goodbye!")
            break
        if op == "history":
            if not history:
                print("No calculations yet.")
            else:
                for item in history:
                    print(" -", item)
            continue

        try:
            if op == "sqrt":
                a = float(input("Enter number: "))
                result = square_root(a)
                entry = f"sqrt({a}) = {result}"
            elif op in binary_ops:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                result = binary_ops[op](a, b)
                entry = f"{a} {op} {b} = {result}"
            else:
                print("Invalid operation.")
                continue

            history.append(entry)
            print("Result:", entry)
        except ValueError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()

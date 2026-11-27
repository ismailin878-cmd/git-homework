"""Simple Calculator - Version 3.0 (Added Power, Modulus & Calculation History)."""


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


def main() -> None:
    history: list[str] = []
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
        "^": power,
        "%": modulus,
    }

    print("=== Calculator v3.0 ===")
    print("Operations: +  -  *  /  ^  %  (type 'history' or 'exit')")

    while True:
        op = input("\nChoose operation (+, -, *, /, ^, %, history, exit): ").strip().lower()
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
        if op not in operations:
            print("Invalid operation.")
            continue

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            result = operations[op](a, b)
            entry = f"{a} {op} {b} = {result}"
            history.append(entry)
            print("Result:", entry)
        except ValueError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()

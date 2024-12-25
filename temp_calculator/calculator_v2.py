def calculate():
    operations = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y if y != 0 else ZeroDivisionError("Cannot divide by zero.")
    }

    while True:
        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            operation = input("Enter an operation (+, -, *, /, q to quit): ").strip()

            if operation.lower() == 'q':
                break

            if operation not in operations:
                raise ValueError("Invalid operation.")
            
            result = operations[operation](num1, num2)

            if isinstance(result, ZeroDivisionError):
                raise result

            print(f"The result is: {result}")

        except ValueError as ve:
            print(f"Error: {ve}")
        except ZeroDivisionError as zde:
            print(f"Error: {zde}")

if __name__ == "__main__":
    calculate()
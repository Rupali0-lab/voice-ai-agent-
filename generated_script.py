**calculator.py**
```python
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y != 0:
        return x / y
    else:
        raise ValueError("Cannot divide by zero")

def main():
    print("Simple Calculator")
    print("------------------")

    while True:
        print("Choose an operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Quit")

        choice = input("Enter your choice (1-5): ")

        if choice == "5":
            print("Goodbye!")
            break

        elif choice in ["1", "2", "3"]:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == "1":
                result = add(num1, num2)
            elif choice == "2":
                result = subtract(num1, num2)
            elif choice == "3":
                result = multiply(num1, num2)

            print(f"{num1} {choice.lower()} {num2}: {result}")

        else:
            try:
                num1 = float(input("Enter first number: "))
                operator = input("Enter operator (+, -, *, /): ")
                num2 = float(input("Enter second number: "))

                if operator == "+":
                    result = add(num1, num2)
                elif operator == "-":
                    result = subtract(num1, num2)
                elif operator == "*":
                    result = multiply(num1, num2)
                elif operator == "/":
                    try:
                        result = divide(num1, num2)
                    except ValueError as e:
                        print(e)

            except ValueError as e:
                print("Invalid input. Please try again.")

if __name__ == "__main__":
    main()
```
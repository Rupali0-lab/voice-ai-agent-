```python
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero")
    else:
        return x / y

def calculator():
    print("Simple Calculator\n")
    
    while True:
        print("\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Quit")
        
        choice = input("Enter your choice (1/2/3/4/5): ")
        
        if choice in ['1', '2', '3']:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            
            if choice == '1':
                print(f"Addition result: {num1} + {num2} = {add(num1, num2)}")
                
            elif choice == '2':
                print(f"Subtraction result: {num1} - {num2} = {subtract(num1, num2)}")
                
            elif choice == '3':
                print(f"Multiplication result: {num1} * {num2} = {multiply(num1, num2)}")
        elif choice in ['4', '5']:
            break
        else:
            print("Invalid input. Please try again.")

calculator()
```
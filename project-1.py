def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b

def clear():
    print("\nCalculator cleared!\n")

def calculate(num1, operator, num2):
    if operator == '+':
        return add(num1, num2)
    elif operator == '-':
        return subtract(num1, num2)
    elif operator == '*':
        return multiply(num1, num2)
    elif operator == '/':
        return divide(num1, num2)
    else:
        return "Invalid operator!"

def main():
    print("=== Simple Command-Line Calculator ===")
    while True:
        print("\nMenu:")
        print("1. Perform a calculation")
        print("2. Clear calculator")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == '1':
            try:
                num1 = float(input("Enter first number: "))
                operator = input("Enter operator (+, -, *, /): ").strip()
                num2 = float(input("Enter second number: "))

                result = calculate(num1, operator, num2)
                print(f"Result: {result}")

            except ValueError:
                print("Invalid input! Please enter numeric values.")

        elif choice == '2':
            clear()

        elif choice == '3':
            print("Exiting calculator. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()

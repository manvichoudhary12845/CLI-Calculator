def add(num1, num2):
    return num1 + num2

def sub(num1, num2):
    return num1 - num2

def mul(num1, num2):
    return num1 * num2

def div(num1, num2):
    if num2 == 0:
        return "Error! Division by zero"
    return num1 / num2

def calculator():
    while True:
        print("\nWelcome to the Calculator")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        choice = input("Enter a number from 1 to 5: ")

        if choice == '5':
            print("Exiting calculator. Goodbye!")
            break

        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid number! Please enter numeric values.")
                continue

            if choice == '1':
                print("Result:", add(num1, num2))
            elif choice == '2':
                print("Result:", sub(num1, num2))
            elif choice == '3':
                print("Result:", mul(num1, num2))
            elif choice == '4':
                print("Result:", div(num1, num2))
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")

# Start the calculator
calculator()

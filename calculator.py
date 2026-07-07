# ============================================
# Simple Calculator
# By: Habiba Mostafa
# Description: Console calculator with history
# ============================================

class Calculator:
    def __init__(self):
        self.history = []

    def add(self, a, b):
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a, b):
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result

    def multiply(self, a, b):
        result = a * b
        self.history.append(f"{a} x {b} = {result}")
        return result

    def divide(self, a, b):
        if b == 0:
            return "Error: Cannot divide by zero"
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result

    def show_history(self):
        if not self.history:
            print("No calculations yet.")
        else:
            print("\n--- Calculation History ---")
            for item in self.history:
                print(f"  • {item}")


def print_menu():
    print("\n" + "="*35)
    print("       SIMPLE CALCULATOR")
    print("="*35)
    print("1. Addition       (+)")
    print("2. Subtraction    (-)")
    print("3. Multiplication (x)")
    print("4. Division       (/)")
    print("5. Show History")
    print("6. Exit")
    print("="*35)


def get_numbers():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        return a, b
    except ValueError:
        print("Error: Please enter valid numbers")
        return None, None


def main():
    calc = Calculator()
    print("Welcome to Simple Calculator!")

    while True:
        print_menu()
        choice = input("Choose (1-6): ").strip()

        if choice == "1":
            a, b = get_numbers()
            if a is not None:
                print(f"Result: {calc.add(a, b)}")

        elif choice == "2":
            a, b = get_numbers()
            if a is not None:
                print(f"Result: {calc.subtract(a, b)}")

        elif choice == "3":
            a, b = get_numbers()
            if a is not None:
                print(f"Result: {calc.multiply(a, b)}")

        elif choice == "4":
            a, b = get_numbers()
            if a is not None:
                print(f"Result: {calc.divide(a, b)}")

        elif choice == "5":
            calc.show_history()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please choose 1-6")


if __name__ == "__main__":
    main()

# Project 01: Interactive Calculator & Unit Converter

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b

def km_to_miles(km):
    return km * 0.621371

def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32

def usd_to_inr(usd):
    # Static exchange rate for demonstration
    return usd * 84.0

def get_valid_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def main():
    while True:
        print("\n=== Interactive Calculator & Unit Converter ===")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Unit Conversion: Kilometers to Miles")
        print("6. Unit Conversion: Celsius to Fahrenheit")
        print("7. Currency Conversion: USD to INR")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == '8':
            print("Exiting the program. Goodbye!")
            break

        if choice in ['1', '2', '3', '4']:
            num1 = get_valid_number("Enter the first number: ")
            num2 = get_valid_number("Enter the second number: ")

            if choice == '1':
                print(f"Result: {num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                print(f"Result: {divide(num1, num2)}")

        elif choice == '5':
            km = get_valid_number("Enter distance in Kilometers: ")
            print(f"{km} km = {km_to_miles(km):.2f} miles")

        elif choice == '6':
            c = get_valid_number("Enter temperature in Celsius: ")
            print(f"{c}°C = {celsius_to_fahrenheit(c):.2f}°F")

        elif choice == '7':
            usd = get_valid_number("Enter amount in USD: ")
            print(f"${usd} USD = ₹{usd_to_inr(usd):.2f} INR")

        else:
            print("Invalid choice! Please select a number between 1 and 8.")

if __name__ == "__main__":
    main()
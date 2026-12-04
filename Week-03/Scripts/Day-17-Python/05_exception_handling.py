# Simple calculator demonstrating exception handling

try:
    # Get two numbers from the user
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))

    # Perform division
    result = first_number / second_number

    print(f"Result: {result}")

except ValueError:
    # Handle input that cannot be converted into a number
    print("Invalid input. Please enter numeric values.")

except ZeroDivisionError:
    # Handle division by zero
    print("Error: Division by zero is not allowed.")

finally:
    # This block executes whether an error occurs or not
    print("Calculator execution completed.")





# Reverse a list without using the built-in reverse() method

def reverse_list(numbers):
    reversed_list = []

    # Start from the last index and move towards the first
    for i in range(len(numbers) - 1, -1, -1):
        reversed_list.append(numbers[i])

    return reversed_list

# Get comma-separated numbers from the user
user_input = input("Enter numbers separated by commas: ")

if user_input.strip() == "":
    numbers = []
else:
    try:
        numbers = [int(value.strip()) for value in user_input.split(",")]

        result = reverse_list(numbers)

        print("Original list:", numbers)
        print("Reversed list:", result)

    except ValueError:
        print("Invalid input. Please enter only whole numbers.")

if user_input.strip() == "":
    print("The list is empty.")



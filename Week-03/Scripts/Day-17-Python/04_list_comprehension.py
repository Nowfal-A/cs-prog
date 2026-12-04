# Reverse a list using a list comprehension

def reverse_list(numbers):
    # Generate elements from the last index to the first
    reversed_list = [
        numbers[i] for i in range(len(numbers) - 1, -1, -1)
    ]

    return reversed_list

# Get comma-separated numbers from the user
user_input = input("Enter numbers separated by commas: ")

if user_input.strip() == "":
    print("The list is empty.")
else:
    try:
        numbers = [int(value.strip()) for value in user_input.split(",")]

        result = reverse_list(numbers)

        print("Original list:", numbers)
        print("Reversed list:", result)

    except ValueError:
        print("Invalid input. Please enter only whole numbers.")






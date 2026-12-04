# Check whether a number is prime or not

def is_prime(number):
    # Numbers less than 2 are not prime
    if number < 2:
        return False

    # Check whether the number is divisible by any value
    for i in range(2, number):
        if number % i == 0:
            return False

    return True

# Get input from the user
try:
    number = int(input("Enter a number: "))

    if is_prime(number):
        print(f"{number} is a prime number.")
    else:
        print(f"{number} is not a prime number.")

except ValueError:
    print("Invalid input. Please enter a whole number.")

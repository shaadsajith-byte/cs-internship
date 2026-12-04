# Prime Number Checker

# Get a number from the user
number = int(input("Enter a number: "))

# Assume the number is prime initially
is_prime = True

# Numbers less than or equal to 1 are not prime
if number <= 1:
    is_prime = False
else:
    # Check whether the number is divisible by any number
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            is_prime = False
            break

# Display the result
if is_prime:
    print(f"{number} is a prime number.")
else:
    print(f"{number} is not a prime number.")

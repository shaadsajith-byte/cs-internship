
# Exception Handling Example

try:
    # Accept input from the user
    number = int(input("Enter a number: "))

    # Calculate the square
    result = number ** 2

    print(f"The square of {number} is {result}")

except ValueError:
    # Handle invalid input
    print("Error: Please enter a valid integer.")

finally:
    # This block executes whether an error occurs or not
    print("Program execution completed.")


# List Reverser

numbers = [10, 20, 30, 40, 50]

# Create an empty list to store reversed elements
reversed_list = []

# Start from the last element and move backwards
for i in range(len(numbers) - 1, -1, -1):
    reversed_list.append(numbers[i])

# Display original and reversed lists
print("Original List:", numbers)
print("Reversed List:", reversed_list)

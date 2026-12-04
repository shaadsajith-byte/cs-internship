
# List Comprehension Example

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Traditional method using a for loop
even_numbers = []

for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

print("Using For Loop:", even_numbers)

# Rewriting the same logic using list comprehension
even_numbers_comp = [
    number for number in numbers if number % 2 == 0
]

print("Using List Comprehension:", even_numbers_comp)

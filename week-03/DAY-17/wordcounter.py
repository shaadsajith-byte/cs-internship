
# Word Frequency Counter

# Get a sentence from the user
sentence = input("Enter a sentence: ")

# Convert the sentence to lowercase
sentence = sentence.lower()

# Split the sentence into individual words
words = sentence.split()

# Create an empty dictionary
word_count = {}

# Count the frequency of each word
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

# Display the word frequencies
print("Word Frequencies:")

for word, count in word_count.items():
    print(f"{word}: {count}")

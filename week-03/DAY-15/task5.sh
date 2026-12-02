#!/bin/bash

set -euo pipefail

# Function to reverse a string
reverse_string() {
    echo "$1" | rev
}

# Ask the user for input
echo "Enter a word:"
read -r input

# Check for empty input
if [[ -z "$input" ]]; then
    echo "Error: No input provided!"
    exit 1
fi

# Call the function
result=$(reverse_string "$input")

echo "Original String: $input"
echo "Reversed String: $result"


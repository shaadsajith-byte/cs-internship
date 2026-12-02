#!/bin/bash

set -euo pipefail

# Ask the user for a file path
echo "Enter the file name:"
read -r filename

# Check whether the file exists
if [[ -f "$filename" ]]; then

    echo "File exists!"

    # Get the file size
    size=$(stat -c%s "$filename")

    echo "File Name: $filename"
    echo "File Size: $size bytes"

else
    echo "Error: File does not exist!"
fi

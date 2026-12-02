#!/bin/bash

set -euo pipefail

# Check whether an argument was provided
if [[ $# -eq 0 ]]; then
    echo "Error: No argument provided!"
    echo "Usage: ./argument_validator.sh <argument>"
    exit 1
else
    echo "Argument received successfully!"
    echo "Provided Argument: $1"
fi

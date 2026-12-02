#!/bin/bash
if [ -f "test.txt" ]; then
    echo "File exists"
elif [ -d "test.txt" ]; then
    echo "It is a directory"
else
    echo "File not found"
fi



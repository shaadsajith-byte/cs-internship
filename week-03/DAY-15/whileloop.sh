#!/bin/bash
count=1

while (( count <= 5 )); do
    echo "Attempt $count"
    (( count++ ))
done

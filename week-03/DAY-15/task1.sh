#!/bin/bash

set -euo pipefail

# Identify the current user
username=$(whoami)
hostname=$(hostname)
current_time=$(date "+%H:%M:%S")

# Display user information
echo "================================"
echo "       USER INFORMATION"
echo "================================"

echo "Welcome, $username!"
echo "Hostname: $hostname"
echo "Current Time: $current_time"

# Check whether the user is root
if [[ "$username" == "root" ]]; then
    echo "Warning: You are running as root."
else
    echo "You are running as a standard user."
fi

echo "================================"

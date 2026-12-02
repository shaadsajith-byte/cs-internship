#!/bin/bash

set -euo pipefail

# List of target IP addresses
ip_list=(
    "192.168.0.1"
    "192.168.0.101"
    "8.8.8.8"
    "1.1.1.1"
)

# Initialize counters
reachable=0
unreachable=0

echo "================================"
echo "     NETWORK CONNECTIVITY TEST"
echo "================================"

for ip in "${ip_list[@]}"
do
    echo ""
    echo "Checking connectivity to $ip..."

    if ping -c 2 -W 2 "$ip" > /dev/null 2>&1; then
        echo " $ip is reachable"
        ((reachable += 1))
    else
        echo " $ip is unreachable"
        ((unreachable += 1))
    fi
done

echo ""
echo "================================"
echo "          FINAL SUMMARY"
echo "================================"

echo "Reachable Hosts: $reachable"
echo "Unreachable Hosts: $unreachable"
echo "Total Hosts Checked: ${#ip_list[@]}"

#!/bin/bash

set -uo pipefail

# Ask for a target until the user types something
input=""
while [[ -z "$input" ]]; do
    read -r -p "Enter a Target: " input
    if [[ -z "$input" ]]; then
        echo "Error: please enter a target!!"
    fi
done

# Timestamp and output directory: recon_output/<target>_<date>/
timestamp="$(date +%Y-%m-%d_%H-%M-%S)"
outdir="recon-output/${input}_${timestamp}"
mkdir -p "$outdir"

# WHOIS function
run_whois() {
    echo "Starting WHOIS lookup for $input"
    whois "$input" > "$outdir/whois_${timestamp}.txt" 2>&1
}

# Nmap function
run_nmap() {
    echo "Starting Nmap scan on $input"
    nmap -F "$input" > "$outdir/nmap_${timestamp}.txt" 2>&1
}

# Dig function
run_dig() {
    echo "Starting DNS lookup for $input"
    dig "$input" > "$outdir/dig_${timestamp}.txt" 2>&1
}

# Main function
main() {
    echo "=============================="
    echo " Starting Reconnaissance"
    echo " Target: $input"
    echo " Output: $outdir"
    echo "=============================="

    run_whois
    run_nmap
    run_dig

    echo "Reconnaissance completed!"
    echo "Results saved in: $outdir"
}

main

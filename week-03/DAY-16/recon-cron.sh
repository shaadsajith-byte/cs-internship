#!/bin/bash

set -uo pipefail

# for cron to understand
export PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"

# config targets, directory and logs 
TARGETS=("scanme.nmap.org" "example.com" "8.8.8.8")
BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
OUT_ROOT="$BASE_DIR/recon-output"
LOG_FILE="$BASE_DIR/recon.log"

#Tool functions
run_whois() {
    whois "$1" > "$2/whois_${timestamp}.txt" 2>&1
}

run_nmap() {
    nmap -F "$1" > "$2/nmap_${timestamp}.txt" 2>&1
}

run_dig() {
    dig "$1" > "$2/dig_${timestamp}.txt" 2>&1
}

# Logging:
log_run() {
    local start="$1" target="$2" status="$3" details="$4"
    echo "$start | target=$target | $status | $details" >> "$LOG_FILE"
}

# --- Scan one target ---
scan_target() {
    local target="$1"
    local start_time outdir
    start_time="$(date '+%Y-%m-%d %H:%M:%S')"
    timestamp="$(date +%Y-%m-%d_%H-%M-%S)"
    outdir="$OUT_ROOT/${target}_${timestamp}"
    mkdir -p "$outdir"

    run_whois "$target" "$outdir"; local whois_rc=$?
    run_nmap  "$target" "$outdir"; local nmap_rc=$?
    run_dig   "$target" "$outdir"; local dig_rc=$?

    local details="whois=$whois_rc nmap=$nmap_rc dig=$dig_rc"

    if [[ $whois_rc -eq 0 && $nmap_rc -eq 0 && $dig_rc -eq 0 ]]; then
        log_run "$start_time" "$target" "SUCCESS" "$details"
    else
        log_run "$start_time" "$target" "FAILURE" "$details"
    fi
}

#Main
main() {
    for target in "${TARGETS[@]}"; do
        scan_target "$target"
    done
}

main

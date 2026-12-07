#!/usr/bin/env bash

set -o nounset

# Define report directory
REPORT_DIR="$HOME/system_health_reports"
REPORT_FILE="$REPORT_DIR/health_report.txt"

# Create report directory
if ! mkdir -p "$REPORT_DIR"; then
    echo "Error: Unable to create report directory." >&2
    exit 1
fi

# Collect system information
HOSTNAME_VALUE=$(hostname)
CURRENT_DATE=$(date)
DISK_USAGE=$(df -h /)

# Check SSH service status
if systemctl is-active --quiet ssh; then
    SSH_STATUS="Running"
elif systemctl is-active --quiet sshd; then
    SSH_STATUS="Running"
else
    SSH_STATUS="Not running"
fi

# Generate report
{
    echo "===== SYSTEM HEALTH REPORT ====="
    echo "Hostname: $HOSTNAME_VALUE"
    echo "Date: $CURRENT_DATE"
    echo ""
    echo "Disk Usage:"
    echo "$DISK_USAGE"
    echo ""
    echo "SSH Service Status: $SSH_STATUS"
    echo "================================"
} > "$REPORT_FILE"

# Display completion message
echo "System health check completed."
echo "Report saved to: $REPORT_FILE"

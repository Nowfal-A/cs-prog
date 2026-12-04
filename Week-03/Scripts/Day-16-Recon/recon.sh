#!/bin/bash

set -u

# Get the target from the command-line argument
TARGET="${1:-}"

# Define project directories
BASE_DIR="$HOME/day16-recon"
OUTPUT_DIR="$BASE_DIR/recon_output"
LOG_FILE="$BASE_DIR/recon.log"

# Check whether a target was provided
if [[ $# -ne 1 ]]; then
    echo "Usage: $0 <IP-or-domain>"
    exit 1
fi

# Create a timestamp for this execution
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")

# Make the target safe to use in a directory name
SAFE_TARGET="${TARGET//[^a-zA-Z0-9.-]/_}"

# Create the output directory
TARGET_DIR="$OUTPUT_DIR/${SAFE_TARGET}_${TIMESTAMP}"
mkdir -p "$TARGET_DIR"

# Record the start time
START_TIME=$(date +"%Y-%m-%d %H:%M:%S")

# Function to run WHOIS
run_whois() {
    echo "Running WHOIS..."
    whois "$TARGET" > "$TARGET_DIR/whois.txt" 2>&1
}

# Function to run Nmap
run_nmap() {
    echo "Running Nmap..."
    nmap -F "$TARGET" > "$TARGET_DIR/nmap.txt" 2>&1
}

# Function to run Dig
run_dig() {
    echo "Running Dig..."
    dig "$TARGET" > "$TARGET_DIR/dig.txt" 2>&1
}

# Main function to execute reconnaissance
main() {
    local status=0

    if ! run_whois; then
        echo "WHOIS encountered an error."
        status=1
    fi

    if ! run_nmap; then
        echo "Nmap encountered an error."
        status=1
    fi

    if ! run_dig; then
        echo "Dig encountered an error."
        status=1
    fi

    # Record the final execution status
    if [[ $status -eq 0 ]]; then
        RESULT="SUCCESS"
    else
        RESULT="FAILURE"
    fi

    echo "Reconnaissance completed: $RESULT"
    echo "Results saved in: $TARGET_DIR"

    # Append execution details to the log
    echo "$START_TIME | Target: $TARGET | Status: $RESULT" >> "$LOG_FILE"

    return "$status"
}

# Execute the main function
main

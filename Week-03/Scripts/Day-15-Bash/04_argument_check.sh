#!/bin/bash

set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Error: Please provide exactly one argument." >&2
    echo "Usage: $0 <name>" >&2
    exit 1
fi

name="$1"

echo "Hello, $name!"
echo "Argument received successfully."


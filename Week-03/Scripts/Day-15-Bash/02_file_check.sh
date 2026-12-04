#!/bin/bash

set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 <filename>" >&2
    exit 1
fi

file="$1"

if [[ -f "$file" ]]; then
    size=$(stat -c%s "$file")
    echo "File exists: $file"
    echo "File size: $size bytes"
else
    echo "Error: File '$file' does not exist." >&2
    exit 1
fi



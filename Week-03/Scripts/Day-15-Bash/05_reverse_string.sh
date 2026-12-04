#!/bin/bash

set -euo pipefail

reverse_string() {
    local input="$1"
    local reversed=""

    for (( i=${#input}-1; i>=0; i-- )); do
        reversed+="${input:i:1}"
    done

    echo "$reversed"
}

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 <string>" >&2
    exit 1
fi

result=$(reverse_string "$1")

echo "Original string: $1"
echo "Reversed string: $result"

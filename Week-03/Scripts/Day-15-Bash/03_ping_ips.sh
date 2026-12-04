#!/bin/bash

set -euo pipefail

ips=("127.0.0.1" "1.1.1.1" "192.0.2.1")

for ip in "${ips[@]}"
do
    echo "Checking $ip..."

    if ping -c 1 -W 2 "$ip" > /dev/null 2>&1; then
        echo "$ip is reachable."
    else
        echo "$ip is unreachable."
    fi

    echo "--------------------"
done




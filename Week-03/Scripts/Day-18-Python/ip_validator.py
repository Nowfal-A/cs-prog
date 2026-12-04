# IP Address Validator Tool
# Validates IP addresses from a text file.

import argparse
import ipaddress
import sys

def validate_ips(filename):
    """Read a file and separate valid and invalid IP addresses."""

    valid_ips = []
    invalid_ips = []

    try:
        # Open the input file and read it line by line
        with open(filename, "r") as file:

            for line_number, line in enumerate(file, start=1):
                ip = line.strip()

                # Skip empty lines
                if not ip:
                    continue

                try:
                    # Validate the IP address
                    ipaddress.ip_address(ip)
                    valid_ips.append(ip)

                except ValueError:
                    invalid_ips.append((line_number, ip))

    except FileNotFoundError:
        print(f"Error: File '{filename}' was not found.")
        return False

    except PermissionError:
        print(f"Error: Permission denied when accessing '{filename}'.")
        return False

    # Display valid IP addresses
    print("\nVALID IP ADDRESSES:")
    if valid_ips:
        for ip in valid_ips:
            print(ip)
    else:
        print("No valid IP addresses found.")

    # Display invalid entries
    print("\nINVALID IP ADDRESSES:")
    if invalid_ips:
        for line_number, ip in invalid_ips:
            print(f"Line {line_number}: {ip}")
    else:
        print("No invalid IP addresses found.")

    # Display summary
    print("\nSUMMARY:")
    print(f"Total valid IPs: {len(valid_ips)}")
    print(f"Total invalid entries: {len(invalid_ips)}")

    return True

def main():
    # Configure command-line argument handling
    parser = argparse.ArgumentParser(
        description="Validate IP addresses from a text file."
    )

    parser.add_argument(
        "--file",
        required=True,
        help="Path to the text file containing IP addresses."
    )

    args = parser.parse_args()

    # Run the IP validation function
    if not validate_ips(args.file):
        sys.exit(1)

if __name__ == "__main__":
    main()





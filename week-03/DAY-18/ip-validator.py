import argparse
import ipaddress
import os
import sys


def validate_ip_file(filename):

    valid_ips = []
    invalid_ips = []

    # Check whether the file exists
    if not os.path.isfile(filename):
        print(f"Error: File not found: {filename}", file=sys.stderr)
        sys.exit(1)

    # Read the IP addresses from the file
    try:
        with open(filename, "r") as file:

            for line_number, line in enumerate(file, start=1):

                ip = line.strip()

                # Skip empty lines
                if not ip:
                    continue

                try:
                    address = ipaddress.ip_address(ip)
                    valid_ips.append(str(address))

                except ValueError:
                    invalid_ips.append((line_number, ip))

    except PermissionError:
        print(f"Error: Permission denied: {filename}", file=sys.stderr)
        sys.exit(1)

    except OSError as error:
        print(f"Error reading file: {error}", file=sys.stderr)
        sys.exit(1)

    # Display the report
    print("\n========== IP VALIDATION REPORT ==========")

    print("\nVALID IP ADDRESSES:")

    if valid_ips:
        for ip in valid_ips:
            print(f"[VALID]   {ip}")
    else:
        print("No valid IP addresses found.")

    print("\nINVALID IP ADDRESSES:")

    if invalid_ips:
        for line_number, ip in invalid_ips:
            print(f"[INVALID] {ip} (Line {line_number})")
    else:
        print("No invalid IP addresses found.")

    print("\n========== SUMMARY ==========")
    print(f"Total valid IPs:   {len(valid_ips)}")
    print(f"Total invalid IPs: {len(invalid_ips)}")
    print(f"Total processed:   {len(valid_ips) + len(invalid_ips)}")

    print("==========================================")

    return valid_ips, invalid_ips


def main():

    parser = argparse.ArgumentParser(
        description="Validate IPv4 and IPv6 addresses from a text file."
    )

    parser.add_argument(
        "--file",
        required=True,
        help="Path to the file containing IP addresses (one per line)"
    )

    args = parser.parse_args()

    validate_ip_file(args.file)


if __name__ == "__main__":
    main()

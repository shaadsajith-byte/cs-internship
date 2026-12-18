
import ipaddress
import sys

filename = "ips.txt"

valid = 0
invalid = 0

try:
    with open(filename, "r") as file:
        for line in file:
            ip = line.strip()

            if not ip:
                continue

            try:
                ipaddress.IPv4Address(ip)
                print(f"{ip} - Valid")
                valid += 1

            except ipaddress.AddressValueError:
                print(f"{ip} - Invalid")
                invalid += 1

    print("\nTotal IPs:", valid + invalid)
    print("Valid IPs:", valid)
    print("Invalid IPs:", invalid)

except FileNotFoundError:
    print("Error: Input file not found.")
    sys.exit(1)

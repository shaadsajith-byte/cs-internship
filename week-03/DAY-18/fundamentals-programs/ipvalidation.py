import ipaddress

ip = "192.168.1.1"

try:
    address = ipaddress.ip_address(ip)
    print("Valid IP address:", address)

except ValueError:
    print("Invalid IP address")

import socket
import sys

def get_ip_address(target):
    try:
        ip_address = socket.gethostbyname(target)
        return ip_address
    except socket.gaierror:
        print(f"Could not resolve hostname: {target}")
        return None
    


def validat_ports(start_port, end_port):
    if start_port < 1 or end_port > 65535:
        print("Port numbers must be between 1 and 65535")
        sys.exit()

    if start_port > end_port:
        print("Starting port must be less than or equal to ending port")
        sys.exit()
    
    return list(range(start_port,end_port + 1))
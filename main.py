import sys 
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from colorama import init, Fore, Style
from utils import get_ip_address, validat_ports
from scanner import PortScanner
from get_service import get_service


init(autoreset=True)

def banner():
    console = Console()
    title = Markdown("# Port Scanner Tool!")
    console.print(Panel(title, style="CYAN"))
    print() 


def get_user_input():
    print(Fore.GREEN + "Enter exit() to quit the program.")
    target = input(Fore.CYAN + "Enter the target IP address or hostname: ")

    if target == "exit()":
            print(Fore.YELLOW + "Exiting the program. Goodbye!")
            sys.exit()

    try:
        start_port = int(input(Fore.CYAN + "Enter the starting port number:  "))
        end_port = int(input(Fore.CYAN + "Enter the ending port number:  "))
    
        if start_port == "exit()":
            print(Fore.YELLOW + "Exiting the program. Goodbye!")
            sys.exit()

        if end_port == "exit()":
            print(Fore.YELLOW + "Exiting the program. Goodbye!")
            sys.exit()

    except ValueError:
        print(Fore.RED + "Invalid input. Please enter a valid port number.")
        sys.exit(1)

    return target, start_port, end_port


def display_ports(open_ports):
    if open_ports:
        for port in open_ports:
            service = get_service(port)
            print(Fore.GREEN + f"Port {port} is open. Service: {service}")
    else:
        print(Fore.YELLOW + "No open ports found.")


def main():
    banner()

    target, start_port, end_port = get_user_input()

    ip_address = get_ip_address(target)

    if not ip_address:
        print(Fore.RED + "Unable to resolve the target. Please check the hostname or IP address and try again.")
        sys.exit()

    ports = validat_ports(start_port, end_port)

    scanner = PortScanner(target, ports)

    open_ports = scanner.return_open_ports()

    if not open_ports:
        print(Fore.YELLOW + "No open ports found.")

    display_ports(open_ports)

if __name__ == "__main__":
    main()
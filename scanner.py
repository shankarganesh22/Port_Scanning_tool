import socket

def scan_ports(target, start_port, end_port):

    print(f"\nScanning target: {target}")
    print(f"Scanning ports {start_port} to {end_port}...\n")

    for port in range(start_port, end_port + 1):

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)

        result = s.connect_ex((target, port))

        if result == 0:
            print(f"Port {port} is OPEN")

        s.close()

    print("\nScan completed.")
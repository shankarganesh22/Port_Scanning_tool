import socket

def get_target():

    target = input("Enter target domain or IP: ")

    try:
        ip = socket.gethostbyname(target)
        print(f"Resolved IP: {ip}")
        return ip

    except socket.gaierror:
        print("Invalid domain name")
        exit()
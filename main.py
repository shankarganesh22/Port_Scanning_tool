from scanner import scan_ports
from utils import get_target

print("===== Simple Port Scanner =====")

target = get_target()

start_port = int(input("Enter starting port: "))
end_port = int(input("Enter ending port: "))

scan_ports(target, start_port, end_port)
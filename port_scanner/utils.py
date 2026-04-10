import socket
import time

def scan_ports(ip, start, end):
    for port in range(start, end+1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)  # délai court
        result = s.connect_ex((ip, port))
        if result == 0:
            print(f"Port {port} : OUVERT")
        else:
            print(f"Port {port} : fermé")
        s.close()
        time.sleep(0.1)  # délai entre les scans

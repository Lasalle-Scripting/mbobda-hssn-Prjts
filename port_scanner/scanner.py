import socket

def validate_ip(ip):
    try:
        socket.inet_aton(ip)
        return True
    except socket.error:
        return False

def parse_ports(ports):
    try:
        start, end = ports.split("-")
        start, end = int(start), int(end)
        if start < 0 or end > 65535 or start > end:
            return None, None
        return start, end
    except:
        return None, None

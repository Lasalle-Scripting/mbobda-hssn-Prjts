from utils import validate_ip, parse_ports
from scanner import scan_ports

def main():
    ip = input("Entrez l'adresse IP cible: ")
    if not validate_ip(ip):
        print("Adresse IP invalide.")
        return

    ports = input("Entrez la plage de ports (ex: 20-100): ")
    start, end = parse_ports(ports)
    if start is None:
        print("Plage de ports invalide.")
        return

    print(f"Scan en cours sur {ip} de {start} à {end}...")
    scan_ports(ip, start, end)

if __name__ == "__main__":
    main()

import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

def scan_port(host, port, timeout=0.2):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            sock.connect((host, port))
            try:
                service = socket.getservbyport(port, 'tcp')
            except OSError:
                service = 'Unknown'
            return port, 'Open', service
    except:
        return port, 'Closed', None

def scan_ports(host, max_port=1024, max_workers=100):
    print(f"Scanning {host} from ports 1 to {max_port} with {max_workers} threads...")
    start = datetime.now()

    open_ports = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(scan_port, host, port) for port in range(1, max_port + 1)]

        for future in as_completed(futures):
            port, status, service = future.result()
            if status == 'Open':
                print(f"{port}: Open")
                print(f"    service name: {service}")
                open_ports.append((port, service))

    duration = (datetime.now() - start).total_seconds()
    print(f"\nScan completed in {duration:.2f} seconds.")
    print(f"Total open ports found: {len(open_ports)}")

# Example usage:
if __name__ == '__main__':
    target_host = input("Enter target IP or hostname: ").strip()
    scan_ports(target_host, max_port=1024, max_workers=100)
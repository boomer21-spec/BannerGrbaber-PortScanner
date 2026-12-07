"""TCP port checking: the engine of the scanner."""

import socket
DEFAULT_TIMEOUT = 1.0

def check_port(host,port,timeout=DEFAULT_TIMEOUT):
    """Return the status of a TCP port on a host."""
    try:
        with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as client:
            client.settimeout(timeout)
            result = client.connect_ex((host,port))
        if result == 0:
            return "open"
        if result in (10013,13,1):
            return "blocked"
        return "closed"
    except socket.timeout:
        return "no-response"
    except PermissionError:
        return "blocked"
    except OSError:
        return "error"
    

def scan_ports(host,ports,timeout=DEFAULT_TIMEOUT):
    """Return a list of (port,status) for each port on the host."""
    results = []
    for port in ports:
        status = check_port(host,port,timeout)
        results.append((port,status))

    return results    

if __name__ == "__main__":
       demo_ports = [21, 22, 80, 443, 8000]
       #scan_ipaddr = []
       for port, status in scan_ports("127.0.0.1", demo_ports):
           print(f"Port {port}: {status}")
   

"""Shared data and helpers for the port scanner."""

import time 
class Stopwatch:
    """Tiny timer: start it, stop it, read the seconds."""
    
    def __init__(self):
        self.start = 0.0
        self.elapsed = 0.0

    def begin(self):
        self.start = time.perf_counter()

    def stop(self):
        self.elapsed = time.perf_counter() - self.start
        return self.elapsed

    
"""shared data and helpers for the port scanner"""

#Constants for port status
OPEN = "open"
CLOSED = "closed"
NO_RESPONSE = "no-response"
BLOCKED = "blocked"
ERROR = "error"
   
WELL_KNOWN_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
}


def service_name(port):
    """return the service for port or unknown."""
    return WELL_KNOWN_PORTS.get(port,"unknown")

def parse_ports(text):
    """Turn strings of port into sorted list of port numbers"""
    ports = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue 
        print(f"Parsing object: {chunk}")
        port = int(chunk)
        if not 1 <= port <= 65535:
            raise ValueError(f"Port {port} is out of range,Range must be in between 1 to 65535.")
        ports.append(port)
    if not ports:
        raise ValueError("No ports given")
    return sorted(set(ports))


   
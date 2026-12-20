"""Shared data and helpers for the port scanner."""

import time
import ipaddress

DEFAULT_TIMEOUT = 1.0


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


# Constants for port status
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
    """Return the service for a port or unknown."""
    return WELL_KNOWN_PORTS.get(port, "unknown")


def parse_ports(text):
    """Turn a comma-separated string into a sorted list of port numbers."""
    ports = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        if "-" in chunk:
            parts = chunk.split("-")
            
            if len(parts) != 2:
                raise ValueError(f"Invalid port range: {chunk}")
            
            start = int(parts[0].strip())
            end = int(parts[1].strip())
            
            if start > end:
                raise ValueError(
                    f"Invalid port range: {chunk}.Start must be <= end."
                )
            if not (1<= start<=65535 and 1<= end <= 65535):
                raise ValueError(
                    "Ports msut be between 1 and 65535."
                )
            ports.extend(range(start,end+1))    
        else:
            port = int(chunk)
            if not 1 <= port <= 65535:
                raise ValueError(
                    f"Port {port} is out of range. Range must be between 1 and 65535."
            )
            ports.append(port)
    if not ports:
        raise ValueError("No ports given")
    return sorted(set(ports))

def expand_targets(text):
    """Expand a comma list of IPs,CIDR nets,dash ranges and hostnames."""
    targets = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if chunk:
            targets.extend(_expand_one(chunk))
    if not targets:
        raise ValueError("no targets given")
    return targets

def _expand_one(chunk):
    """Expand one token into a list of target addresses."""
    try:
        net = ipaddress.ip_network(chunk,strict=False)
    except ValueError:
        net = None
    if net is not None:
        if net.num_addresses == 1:
            return [str(net.network_address)]
        return [str(host) for host in net.hosts()]
    
    if "-" in chunk: 
        start_text, end_text = chunk.split("-",1)
        start = ipaddress.ip_address(start_text.strip())
        end = ipaddress.ip_address(end_text.strip())
        if int(start) > int(end):
            raise ValueError(f"range {chunk} goes backwards")
        return [str(ipaddress.ip_address(ip)) for ip in range(int(start), int(end)+1)]
    return [chunk]  #not an IP form pass through as a hostname
    
        

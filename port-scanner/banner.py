"""Banner grabbing: read the greetings services volunteer."""

import argparse
import socket
import logging
import threading
import utils
import re

log = logging.getLogger("portscanner")

BANNER_SEMAPHORE = threading.Semaphore(20)

def polite_grab_banner(host,port,timeout=utils.DEFAULT_TIMEOUT):
    """Grab a banner with a gloabal cap on simultaneous grabs."""
    with BANNER_SEMAPHORE:
        return grab_banner(host,port,timeout)

def grab_banner(host, port, timeout=utils.DEFAULT_TIMEOUT):
    """Connect and read a greeting a service volunteers. Return None if silent."""

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(timeout)
            client.connect((host, port))
            data = client.recv(1024)

    except TimeoutError as exc:
        log.debug("no banner from %s:%s (%s)", host, port, type(exc).__name__)
        return None

    except ConnectionRefusedError as exc:
        log.debug("no banner from %s:%s (%s)", host, port, type(exc).__name__)
        return None

    except OSError as exc:
        log.debug("no banner from %s:%s (%s)", host, port, type(exc).__name__)
        return None

    if not data:
        log.debug("no banner from %s:%s (empty response)", host, port)
        return None

    banner = data.decode(errors="replace").strip()

    log.debug(
        "grab_banner %s:%s -> %s chars",
        host,
        port,
        len(banner or "")
    )

    return banner

def http_banner(host, port=80, timeout=utils.DEFAULT_TIMEOUT):
    """Send an HTTP request and return the response headers."""
    request = (
        f"GET / HTTP/1.1\r\n"
        f"Host: {host}\r\n"
        f"Connection: close\r\n"
        f"\r\n"
    )
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(timeout)
            client.connect((host, port))
            client.sendall(request.encode())
            chunks = []
            while True:
                data = client.recv(1024)
                if not data:
                    break
                chunks.append(data)
    except (TimeoutError, OSError):
        return None

    text = b"".join(chunks).decode(errors="replace")
    return text.split("\r\n\r\n", 1)[0]

SERVICE_PATTERNS = [
    (re.compile(r"OpenSSH[_ ]([\d.]+)"),"OpenSSH"),
    (re.compile(r"nginx/([\d.]+)"),"nginx"),
    (re.compile(r"Apache[/ ]([\d.]+)"),"Apache"),
    (re.compile(r"vsftpd[ /]([\d.]+)"),"vsftpd"),
    (re.compile(r"SSH-2\.0-(\S+)"),"SSH"),    
]
def parse_service(banner):
    """Pull a product and versions out of a banner.None if unknown."""
    if not banner:
        return None
    for pattern, name in SERVICE_PATTERNS:
        found = pattern.search(banner)
        if found:
            return f"{name} {found.group(1)}"
    return None
    
    
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Grab service banner")
    parser.add_argument("--host", required=True)
    parser.add_argument("--port", type=int, default=22)
    parser.add_argument(
        "--http",
        action="store_true",
        help="send a GET request instead of waiting for a banner",
    )

    args = parser.parse_args()

    if args.http:
        head = http_banner(args.host, args.port)
    else:
        head = grab_banner(args.host, args.port)
    if head:
        print(
            f"HTTP head from {args.host}:{args.port}:"
            if args.http
            else f"Banner from {args.host}:{args.port}:"
        )
        for line in head.splitlines():
            print("  " + line)
    else:
        print(f"No answer from {args.host}:{args.port}.")

# Python Banner Grabber

## About the Project

This project is part of my cybersecurity and networking learning journey. I built a simple Python-based Banner Grabber to understand how network services communicate and how to collect service banners using TCP sockets.

Banner grabbing is a technique used to identify services running on open network ports by reading information returned by the server.

## Features

- Connects to a target host using TCP sockets.
- Accepts a hostname and port number.
- Receives server banner information.
- Handles socket timeouts and connection errors.
- Converts received bytes into readable text.
- Uses `errors="replace"` to handle invalid characters safely.
- Closes socket connections using `finally`.

## Technologies Used

- Python 3
- Socket Programming
- TCP/IP Networking
- Command Line Interface (CLI)

## Project Structure

```text
banner-grabber/
│
├── banner.py
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate into the project

```bash
cd banner-grabber
```

### 3. Run the script

```bash
python banner.py --host scanme.nmap.org --port 80
```

You can also test an FTP service:

```bash
python banner.py --host ftp.gnu.org --port 21
```

For an SSH-enabled machine that you own:

```bash
python banner.py --host YOUR_SERVER_IP --port 22
```

Note: These commands are examples. The target service must be reachable and accepting connections.

## Concepts Learned

### 1. TCP Socket Programming

Used Python's `socket` module to establish TCP connections with remote hosts.

```python
client.connect((host, port))
```

### 2. Receiving Data

Used `recv(1024)` to receive up to 1024 bytes from the connected server.

```python
data = client.recv(1024)
```

### 3. Exception Handling

Used `try` and `except` to handle:

- `socket.timeout`
- `OSError`

This prevents common connection failures from crashing the program.

### 4. Resource Management

Used `finally` to ensure that the socket connection is closed.

```python
finally:
    client.close()
```

### 5. Byte Decoding

Converted received network bytes into readable text.

```python
data.decode(errors="replace").strip()
```

The `errors="replace"` option replaces invalid characters instead of raising a decoding error.

## Protocol Experiments

### HTTP – Port 80

Tested:

```bash
python banner.py --host scanme.nmap.org --port 80
```

**Observation:**

HTTP servers generally wait for the client to send an HTTP request before returning a response.

Therefore, simply connecting and waiting for a banner may result in a timeout.

### FTP – Port 21

Tested:

```bash
python banner.py --host ftp.gnu.org --port 21
```

**Observation:**

FTP servers generally send a greeting when a client connects.

A typical FTP greeting looks like:

```text
220 FTP Server Ready
```

However, the connection depends on the server being available and allowing FTP traffic.

### SSH – Port 22

Planned experiment:

```bash
python banner.py --host YOUR_SERVER_IP --port 22
```

**Observation:**

SSH servers generally send an identification banner immediately after a TCP connection is established.

Example:

```text
SSH-2.0-OpenSSH_9.6
```

SSH testing should be performed against a machine I own or have permission to test.

## Important Learning

An open port does not always mean that a banner will be received immediately.

Different protocols behave differently:

| Protocol | Port | Server behaviour |
|---|---:|---|
| HTTP | 80 | Usually waits for an HTTP request |
| FTP | 21 | Usually sends a greeting |
| SSH | 22 | Usually sends an identification banner |
| HTTPS | 443 | Requires a TLS handshake |

## Challenges Faced

- Connected to an open HTTP port but did not receive a banner.
- Learned that HTTP waits for a client request.
- Experienced difficulties connecting to FTP.
- Learned that server availability and network restrictions can affect banner grabbing.
- Understood why byte decoding and exception handling are important.

## What I Learned

Through this project, I learned:

- Basic TCP socket programming in Python.
- How client-server communication works.
- The purpose of IP addresses and port numbers.
- How banner grabbing helps identify network services.
- Differences between HTTP, FTP, and SSH communication.
- How to handle network errors and timeouts.
- Why received network data must be decoded.

## Future Improvements

- Add HTTP request support.
- Add HTTPS support using TLS.
- Improve timeout and connection error reporting.
- Display cleaner service information.
- Support multiple ports.
- Improve command-line output.

## Disclaimer

This project is created for educational purposes and authorized cybersecurity testing only.

Only scan systems and services that I own or have explicit permission to test.

---

**Project Status:** Learning and Development in Progress 🚀
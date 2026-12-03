Banner Grabber - "a multi-threaded TCP port scanner and banner grabber built while learning Python."

# TCP Port Scanner

A Python-based TCP Port Scanner that identifies open and closed ports on a target host. The tool uses TCP socket connections to check port availability and provides structured scanning results, commonly associated service names, and execution time.

## Features

- **TCP Port Scanning:** Checks whether specified TCP ports are accessible on a target host.
- **Custom Port Selection:** Allows users to specify individual ports through command-line arguments.
- **Configurable Timeout:** Sets a custom connection timeout for each port.
- **Command-Line Interface:** Uses Python's `argparse` module to accept user inputs.
- **Well-Known Port Identification:** Maps common port numbers to their associated services, such as FTP, SSH, HTTP, HTTPS, and MySQL.
- **Execution Time Measurement:** Uses a custom Stopwatch utility to calculate the total scanning duration.
- **Aligned Terminal Output:** Displays port numbers, their statuses, and service names in a readable table.
- **Scan Summary:** Displays the total number of scanned ports, open ports, and time taken.
- **Input Validation:** Validates port numbers and handles invalid input.

## Technologies Used

- Python 3.13
- Socket Programming
- TCP/IP Networking
- argparse
- time
- sys
- Git
- Ruff (Python Linter)

## Project Structure

```text
BannerGrabber-PortScanner/
│
├── port-scanner/
│   ├── main.py
│   ├── scanner.py
│   ├── utils.py
│   └── .venv/
│
├── README.md
└── .gitignore
```

*Adjust the structure above if your actual project has a different folder layout.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the project directory

```bash
cd BannerGrabber-PortScanner/port-scanner
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Run the scanner

```bash
python main.py --host 127.0.0.1
```

## Usage

The scanner accepts three command-line arguments:

| Argument | Description | Default |
|---|---|---|
| `--host` | Target IP address or hostname | Required |
| `--ports` | Comma-separated list of TCP ports | 21,22,25,80,443 |
| `--timeout` | Connection timeout in seconds | 1.0 |

### Example 1: Scan default ports

```bash
python main.py --host 127.0.0.1
```

### Example 2: Scan custom ports

```bash
python main.py --host 127.0.0.1 --ports 21,22,80,443
```

### Example 3: Set custom timeout

```bash
python main.py --host 127.0.0.1 --ports 22,80,443 --timeout 2
```

## Sample Output

The following is an illustrative example:

```text
Scanning 127.0.0.1 on 5 ports...

   Port  Status        Service
     21  closed        FTP
     22  open          SSH
     25  closed        SMTP
     80  open          HTTP
    443  closed        HTTPS

2 of 5 ports are open
(scan took 3.5 seconds)
```

Actual results depend on the target machine and its network configuration.

## How It Works

1. The user provides a target host, port list, and timeout through command-line arguments.
2. The `argparse` module processes the command-line inputs.
3. The `parse_ports()` function validates, removes duplicates, and sorts the port numbers.
4. The `Stopwatch` class starts measuring execution time.
5. The `scan_ports()` function in `scanner.py` creates TCP sockets and attempts connections to the specified ports.
6. The scanner collects the connection results.
7. The `service_name()` utility maps port numbers to commonly associated service names.
8. The program displays the scanning results and total execution time.

## Project Modules

### main.py
Handles command-line arguments, input validation, scan execution, and result presentation.

### scanner.py
Contains the core TCP socket scanning functionality. It attempts connections using `socket.connect_ex()` and determines port availability based on connection results.

### utils.py
Contains reusable utility functionality, including:
- Stopwatch class for measuring scan duration.
- Service-name lookup for well-known port numbers.

## Limitations

- The scanner performs TCP connection checks; it does not establish whether an application-level service is functioning correctly.
- Service names are based on commonly assigned port numbers and are not verified through service fingerprinting.
- Network firewalls and filtering can affect scan results.
- The current implementation scans the supplied ports sequentially, unless parallel scanning is implemented separately.
- A port accepting a TCP connection does not guarantee that the service is secure or operational.

## Future Improvements

- Implement concurrent port scanning using Python threading or asynchronous programming.
- Add banner grabbing to identify service versions and application information.
- Export scan results into CSV or JSON files.
- Add detailed error handling for unreachable hosts and connection timeouts.
- Improve service identification through application-level responses.
- Introduce progress indicators for larger scans.

## Security and Responsible Usage

Use this tool only on systems you own or have explicit permission to test. Unauthorized port scanning may violate organizational policies or applicable laws.

## Author

Developed as part of a Python networking and cybersecurity internship project.
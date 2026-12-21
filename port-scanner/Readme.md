# Port Scanner & Banner Grabber

A multithreaded TCP port scanner and banner grabber built with Python as a month-long learning project.

The tool scans TCP ports, identifies open services, grabs service banners, and detects software names and versions. It also supports concurrent scanning, live progress updates, graceful interruption, and JSON/CSV report generation.

## Features

- **TCP Port Scanning:** Identifies open and closed TCP ports on a target.
- **Multithreading:** Uses `ThreadPoolExecutor` to scan multiple ports concurrently.
- **Configurable Workers:** Supports `--max-workers` to control the number of concurrent scanning tasks.
- **Port Range Support:** Accepts individual ports, comma-separated ports, and port ranges.
- **Multiple Targets:** Supports scanning multiple target hosts.
- **Connection Timeout:** Allows users to configure connection timeouts.
- **Service Identification:** Identifies common services based on port numbers.
- **Banner Grabbing:** Retrieves service banners from open ports.
- **Service Fingerprinting:** Uses regular expressions to identify software names and versions from banners.
- **Live Progress Updates:** Displays scanning progress while the scan is running.
- **Concurrency Control:** Uses `threading.Semaphore` to limit simultaneous banner-grabbing operations.
- **Graceful Interruption:** Handles `Ctrl+C` and stops scanning safely.
- **Partial Results:** Preserves and displays completed scan results when interrupted.
- **JSON and CSV Reports:** Exports scan results in structured formats.
- **Timestamped Reports:** Automatically saves reports inside the `reports/` directory.
- **Logging:** Records application events and errors.
- **Input Validation:** Checks command-line arguments and port inputs.

## Ethical Use (Read First)

This tool performs active network scanning. Use it only on systems you own or have explicit permission to test.

Permitted practice targets include:

- Your own machine (`127.0.0.1`).
- Systems in your own lab.
- `scanme.nmap.org`, following Nmap's published usage guidelines.

For any other system, obtain permission from the owner before sending scanning traffic.

**Authorization must always come before scanning.**

Do not use this tool to access systems, disrupt services, or perform unauthorized security testing.

## Requirements

- Python 3.9 or later.
- No external Python packages required for core functionality.

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/boomer21-spec/BannerGrbaber-PortScanner.git
```

**2. Navigate to the project directory**

```bash
cd BannerGrbaber-PortScanner
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

**5. Install development dependencies (if required)**

```bash
pip install -r requirements.txt
```

If you are setting up the project's Git hooks, install pre-commit if it is listed in your development requirements, then run:

```bash
pre-commit install
```

## Usage

All examples below use `127.0.0.1` as the target. Only replace it with another host when you have authorization to scan that system.

### 1. Basic Port Scan

```bash
python main.py --host 127.0.0.1
```

### 2. Scan Specific Ports

```bash
python main.py --host 127.0.0.1 --ports 22,80,443,3306
```

### 3. Scan a Port Range

```bash
python main.py --host 127.0.0.1 --ports 1-100
```

### 4. Configure Worker Count

```bash
python main.py --host 127.0.0.1 --ports 1-100 --max-workers 20
```

The `--max-workers` option controls how many scanning tasks can run concurrently. Lower values can help reduce network load.

### 5. Configure Connection Timeout

```bash
python main.py --host 127.0.0.1 --timeout 0.5
```

The timeout determines how long the scanner waits for a connection attempt before moving on.

### 6. Scan Multiple Targets

```bash
python main.py --host 127.0.0.1 --targets 127.0.0.0/30 --ports 22,80,443 --timeout 2
```

The `--targets` option supports scanning multiple hosts using a target list or network range, according to the project's target expansion implementation.

**Estimated scan cost:**

A simple sequential upper-bound estimate can be calculated as:

```text
Estimated Time = Number of Targets × Number of Ports × Timeout
```

Example:

```text
5 targets × 3 ports × 2 seconds = 30 seconds
```

Actual execution time may differ because the scanner uses multithreading, and connection attempts can finish earlier than the timeout.

### 7. Enable Banner Grabbing

```bash
python main.py --host 127.0.0.1 --ports 22,80 --banners
```

The `--banners` option enables banner grabbing and service fingerprinting on open ports.

### 8. Generate a JSON Report

```bash
python main.py --host 127.0.0.1 --json
```

JSON reports contain information such as the target host, scan timestamp, port numbers, port statuses, and service names.

### 9. Generate a CSV Report

```bash
python main.py --host 127.0.0.1 --csv
```

CSV reports organize scan results into columns that can be opened using spreadsheet applications.

### 10. Generate Both Reports

```bash
python main.py --host 127.0.0.1 --ports 1-100 --json --csv
```

Generated reports are automatically saved in the `reports/` directory.

## Example Output

Example of what a terminal scan could look like:

```text
Scanning 127.0.0.1 on 100 ports...

Progress: 25/100 ports checked
Progress: 50/100 ports checked
Progress: 75/100 ports checked
Progress: 100/100 ports checked

Scan completed.

Open Ports:
22/tcp  OPEN  SSH
80/tcp  OPEN  HTTP
```

*Output is illustrative. Actual results depend on the target system and its running services.*

## How It Works

The project is divided into separate Python modules. Each module handles a specific responsibility.

```text
main.py
   |
   v
scanner.py
   |
   v
banner.py
   |
   v
utils.py
   |
   v
report.py
```

Additional modules handle logging and automated testing.

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | Handles command-line arguments, starts scans, displays progress, and manages reports. |
| `scanner.py` | Performs TCP scanning using a thread pool and manages scanning progress. |
| `banner.py` | Retrieves service banners and controls concurrent banner-grabbing operations. |
| `utils.py` | Handles port parsing, target expansion, validation, and helper functions. |
| `report.py` | Generates JSON and CSV reports. |
| `logger.py` | Configures application logging. |
| `tests/` | Contains automated tests for the project. |

## Understanding Service Fingerprinting

Service fingerprinting attempts to identify the software running on an open port.

It works by retrieving a service banner and comparing the received text against predefined patterns.

For example:

- **Banner:** Information returned by a service when a connection is established.
- **Regular Expressions (Regex):** Patterns used to find software names and version numbers.
- **`re.compile()`:** Compiles a regex pattern for reuse.
- **`re.search()`:** Searches the banner text for a matching pattern.
- **`group(1)`:** Extracts the first captured value, such as a software version.
- **`parse_service()`:** Processes banner text and identifies matching software and versions.

The scanner uses the `--banners` flag to enable this functionality.

Note: Banner-based identification is not always accurate. Some services do not return banners, and some may provide incomplete or misleading information.

## Live Progress Reporting

The scanner displays progress while scanning multiple ports.

Example:

```text
Scanning 127.0.0.1 on 100 ports...

Progress: 25/100 ports checked
Progress: 50/100 ports checked
Progress: 75/100 ports checked
Progress: 100/100 ports checked
```

Progress reporting uses a callback function passed from `main.py` to `scanner.py`.

This keeps the scanning logic separate from terminal output.

## Graceful Shutdown

Press `Ctrl+C` to interrupt an ongoing scan.

The scanner uses:

- `KeyboardInterrupt` to detect user interruption.
- `threading.Event` to communicate the stop request.
- `cancel_futures=True` to cancel pending tasks.
- Partial result collection to preserve completed scan information.

When interrupted, the scanner displays the available results and exits with status code `130`.

## Testing

The project uses Python's built-in `unittest` framework for automated testing.

Tests cover:

- Port parsing (`parse_ports`).
- Target expansion (`expand_targets`).
- Service fingerprinting (`parse_service`).
- Socket scanning behavior using mocked connections.

Run the tests using:

```bash
python -m unittest discover -s tests -t . -v
```

Mock objects simulate socket connections, allowing scanner behavior to be tested without making real network connections.

## Exit Codes

| Exit Code | Meaning |
|---|---|
| `0` | Scan completed and at least one open port was found. |
| `1` | Scan completed but no open ports were found. |
| `2` | Invalid input or command-line arguments. |
| `130` | Scan interrupted by the user using `Ctrl+C`. |

## Project Structure

```text
BannerGrbaber-PortScanner/
│
├── main.py
├── scanner.py
├── banner.py
├── utils.py
├── logger.py
├── report.py
│
├── reports/
├── tests/
│
├── README.md
├── .gitignore
└── requirements.txt
```

## Future Improvements (v1.1)

Possible improvements planned for future versions:

- Per-host rate limiting.
- TLS banner grabbing support.
- Improved service fingerprinting.
- Fingerprint results exported to CSV.
- Additional automated tests.
- More detailed scan summaries and reporting.

## Disclaimer

This project was developed as a Python learning project for educational purposes and authorized security testing.

The developer is not responsible for unauthorized scanning or misuse of this tool. Users are responsible for obtaining the necessary permissions before scanning any network or system.
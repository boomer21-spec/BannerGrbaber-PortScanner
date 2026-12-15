# Banner Grabber & Port Scanner

A Python-based network scanning tool that identifies open TCP ports, detects associated services, and retrieves service banners. It uses multithreading for efficient scanning while providing configurable worker limits, live progress updates, graceful interruption, and report generation.

## Features

- **TCP Port Scanning:** Scans specified TCP ports and identifies open and closed ports.
- **Multithreading:** Uses `ThreadPoolExecutor` to scan multiple ports concurrently.
- **Configurable Worker Limit:** Supports `--max-workers` to control the maximum number of concurrent scanning workers.
- **Live Progress Reporting:** Displays scanning progress as ports are completed, keeping users informed during longer scans.
- **Port Range Support:** Supports individual ports, comma-separated ports, and port ranges.
- **Service Identification:** Identifies common services associated with port numbers.
- **Banner Grabbing:** Retrieves service banners to gather information about running services.
- **Semaphore-Based Concurrency Control:** Uses `threading.Semaphore` to limit simultaneous banner-grabbing operations.
- **Graceful Interruption:** Handles Ctrl+C using `KeyboardInterrupt` and `threading.Event`, cancels pending tasks, and preserves completed scan results.
- **Partial Results:** Displays completed results even when a scan is interrupted.
- **JSON Reporting:** Exports scan results in structured JSON format.
- **CSV Reporting:** Exports scan results in spreadsheet-friendly CSV format.
- **Timestamped Reports:** Automatically generates timestamped report filenames inside the `reports/` directory.
- **Logging:** Records relevant application events and errors.
- **Input Validation:** Validates command-line arguments and port inputs.

## Requirements

- Python 3.9 or later
- No external Python packages required for the core functionality.

## Installation

Clone the repository:

```bash
git clone https://github.com/boomer21-spec/BannerGrbaber-PortScanner.git
```

Navigate into the project directory:

```bash
cd BannerGrbaber-PortScanner
```

## Usage

### Basic Port Scanning

```bash
python main.py --host 127.0.0.1
```

### Scan Specific Ports

```bash
python main.py --host 127.0.0.1 --ports 22,80,443,3306
```

### Scan a Port Range

```bash
python main.py --host 127.0.0.1 --ports 1-100
```

### Configure Worker Count

```bash
python main.py --host 127.0.0.1 --ports 1-100 --max-workers 20
```

The `--max-workers` option controls how many scanning tasks can execute concurrently. Lower worker counts help reduce network load.

### Configure Connection Timeout

```bash
python main.py --host 127.0.0.1 --timeout 0.5
```

### Generate JSON Report

```bash
python main.py --host 127.0.0.1 --json
```

JSON reports contain the target host, scan timestamp, port numbers, statuses, and associated service names.

### Generate CSV Report

```bash
python main.py --host 127.0.0.1 --csv
```

CSV reports contain host, port, status, and service information in tabular format.

### Generate Both JSON and CSV Reports

```bash
python main.py --host 127.0.0.1 --ports 1-100 --json --csv
```

Reports are automatically saved in the `reports/` directory. Generated reports are excluded from Git tracking.

## Live Progress Reporting

The scanner provides progress updates while scanning multiple ports.

Example:

```text
Scanning 127.0.0.1 on 100 ports...
  progress: 25/100 ports checked
  progress: 50/100 ports checked
  progress: 75/100 ports checked
  progress: 100/100 ports checked
```

Progress reporting uses a callback function passed from `main.py` to `scanner.py`. This keeps scanning logic separate from terminal output.

## Graceful Shutdown

Press `Ctrl+C` to interrupt an ongoing scan.

The scanner uses:

- `KeyboardInterrupt` to detect user interruption.
- `threading.Event` to communicate the stop request.
- `cancel_futures=True` to cancel pending tasks.
- Partial result collection to preserve completed scan information.

An interrupted scan prints the available results and exits with status code `130`.

## Exit Codes

| Exit Code | Meaning |
|---|---|
| `0` | Scan completed and at least one open port was found. |
| `1` | Scan completed but no open ports were found. |
| `2` | Invalid input or command-line arguments. |
| `130` | Scan interrupted by the user using Ctrl+C. |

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
├── reports/
├── README.md
├── .gitignore
└── requirements.txt
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | Command-line interface, argument handling, progress display, and report generation. |
| `scanner.py` | TCP port scanning, thread pool management, and progress callbacks. |
| `banner.py` | Service banner grabbing and semaphore-based concurrency control. |
| `utils.py` | Helper functions, validation, and service identification. |
| `logger.py` | Application logging configuration. |
| `report.py` | JSON and CSV report generation. |

## Scanning Policy and Ethics

This tool performs active network scanning and must only be used for authorized security testing and educational purposes.

Permitted scanning targets:

- Your own machine (`127.0.0.1`).
- Systems in your own lab that you own.
- `scanme.nmap.org`, Nmap's public practice host, within its published usage guidelines.

Never scan systems without explicit permission from their owners.

Obtain written authorization before conducting any security testing.

Keep worker counts reasonable, avoid excessive connection attempts, and respect the availability of shared systems.

An open port is not permission to access a system. Authorization must always come first.

## Disclaimer

This project is intended for educational purposes and authorized security testing only. The developer is not responsible for unauthorized use or misuse of this tool.
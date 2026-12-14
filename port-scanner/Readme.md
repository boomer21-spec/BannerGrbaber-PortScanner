# TCP Port Scanner

A Python-based TCP Port Scanner that checks whether ports on a target host are open, closed, blocked, or unresponsive. It also supports service banner grabbing, HTTP response headers, debug logging, and concurrent scanning using Python's `ThreadPoolExecutor`.

## Features

- **TCP Port Scanning:** Checks TCP ports using Python's socket library.
- **Port Classification:** Identifies ports as OPEN, CLOSED, BLOCKED, NO_RESPONSE, or ERROR.
- **Banner Grabbing:** Attempts to retrieve service greetings from open ports.
- **HTTP Banner Detection:** Sends an HTTP GET request and retrieves response headers.
- **Multithreading:** Scans multiple ports concurrently.
- **Thread Pool Management:** Uses `ThreadPoolExecutor` to reuse a fixed number of worker threads.
- **Configurable Workers:** Allows users to control concurrency using `--max-workers`.
- **Progress Tracking:** Supports progress callbacks to report completed scanning tasks.
- **Logging:** Uses Python's logging module with a shared `portscanner` logger.
- **Debug Mode:** Provides detailed information about port checks and banner-grabbing failures.
- **Sorted Results:** Returns scan results sorted by port number.

## Project Structure

```text
TCP-Port-Scanner/
│
├── main.py          # Main scanner application and CLI
├── scanner.py       # TCP port scanning engine
├── banner.py        # Service banner grabbing and HTTP headers
├── utils.py         # Shared constants and utilities
├── README.md        # Project documentation
└── requirements.txt # Project dependencies (if applicable)
```

## Technologies Used

- Python 3
- Socket Programming
- Threading
- Concurrent Futures
- Argparse
- Python Logging

## Installation

**1. Clone the repository**

```bash
git clone <your-repository-url>
```

**2. Navigate to the project directory**

```bash
cd TCP-Port-Scanner
```

**3. Run the scanner**

No third-party packages are required for the core functionality because it uses Python's standard library.

## Usage

### 1. Basic Port Scanning

Scan a target host:

```bash
python main.py --host 127.0.0.1
```

### 2. Configure Maximum Workers

Control the number of concurrent worker threads using `--max-workers`.

```bash
python main.py --host 127.0.0.1 --max-workers 20
```

For example:

```bash
python main.py --host 127.0.0.1 --max-workers 50
```

The default worker count is 50.

### 3. Banner Grabbing

Retrieve a service banner from a target port:

```bash
python banner.py --host 127.0.0.1 --port 22
```

### 4. HTTP Banner Grabbing

Send an HTTP GET request and retrieve response headers:

```bash
python banner.py --host example.com --port 80 --http
```

### 5. Enable Debug Logging

Use `--verbose` to display detailed debug messages:

```bash
python banner.py --host example.com --port 22 --verbose
```

Debug logging provides information about:
- Port-checking results.
- Successfully retrieved banners.
- Connection timeouts.
- Connection refusals.
- Socket errors.
- Empty banner responses.

## Port Status Classification

The scanner identifies TCP port states using the following classifications:

| Status | Description |
|---|---|
| OPEN | Connection successfully established. |
| CLOSED | Connection was refused or unsuccessful. |
| BLOCKED | Connection blocked due to permission restrictions. |
| NO_RESPONSE | Connection timed out. |
| ERROR | An operating-system socket error occurred. |

## Concurrent Scanning

The scanner uses Python's `ThreadPoolExecutor` to execute multiple port-checking tasks concurrently.

Instead of creating one thread for every port, a fixed number of worker threads are created and reused.

### Important Components

**ThreadPoolExecutor**

Manages a pool of worker threads.

```python
with ThreadPoolExecutor(max_workers=max_workers) as pool:
```

**submit()**

Submits port-checking tasks to the executor.

```python
pool.submit(check_port, host, port, timeout)
```

**Future**

Represents the result of an asynchronous task.

```python
future.result()
```

**as_completed()**

Retrieves tasks in the order they finish.

```python
for future in as_completed(futures):
    status = future.result()
```

**Progress Callback**

Reports completed tasks and total tasks:

```python
progress(done, total)
```

### Benefits of Thread Pooling

- Reduces unnecessary thread creation.
- Improves performance for I/O-bound network scanning.
- Controls the number of concurrent workers.
- Automatically manages worker cleanup.
- Supports progress reporting.

## Logging

The project uses a shared logger:

```python
log = logging.getLogger("portscanner")
```

Debug messages are generated using:

```python
log.debug()
```

Logging helps identify what happens during port scanning and banner grabbing, making debugging easier.

## Safety and Responsible Use

This tool is intended for educational purposes and authorized network testing.

- Only scan systems you own or have permission to test.
- Respect network policies and access restrictions.
- Avoid excessive scanning of external systems.
- Use reasonable worker limits to reduce unnecessary network traffic.

## Future Improvements

Potential enhancements include:

- Improved scan progress display.
- Service and version detection.
- Export scan results to CSV or JSON.
- Additional scanning protocols.
- Configurable connection timeouts.
- More efficient task submission for very large port ranges.

## Author

Developed as a Python networking and concurrent programming project.

## License

For educational and authorized testing purposes.

## Scanning policy and ethics

This tool performs active network scanning. It is designed for educational purposes and authorized network testing.

This tool may ONLY be used against:

- Your own machine (`127.0.0.1`).
- Systems in your own lab that you own or are explicitly authorized to test.
- `scanme.nmap.org`, Nmap's public practice host, subject to its published usage rules.

### Authorization requirements

- Never scan systems without permission from their owner.
- Obtain written authorization BEFORE starting a scan against another organization's systems.
- Follow the scope and restrictions specified in the authorization.
- An open port is not an invitation to access a system.

### Responsible scanning practices

- Keep worker counts low, especially when testing shared systems.
- Avoid excessive connection attempts and unnecessarily large scans.
- Use reasonable connection timeouts.
- Respect network policies and service availability.
- Stop scanning if the activity causes unexpected disruption.
- Never use this tool to disrupt, damage, or gain unauthorized access to systems.

### Our commitment

This project prioritizes responsible security testing, transparency, and respect for network owners.

**Authorization comes first. Performance comes second.**
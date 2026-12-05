# WLAN Automation Using Python

A hands-on Python project focused on learning Wi-Fi testing, WLAN automation, network monitoring, and practical networking concepts.

This repository documents my journey of developing Python skills for Wi-Fi Automation Testing through daily exercises and practical mini-projects.

## Project Overview

The project covers practical implementations of:

- Network interface discovery and monitoring.
- Wi-Fi connection information retrieval.
- Python-based network data collection.
- WLAN testing concepts and automation fundamentals.
- Wi-Fi connection analysis and basic connection health assessment.
- Gradually developing reusable Wi-Fi testing scripts.

## Day-wise Projects

### Day 1: Network Interface Inventory

**File:** `wlan_network_inventory.py`

**Features:**

- Operating system and Python version detection.
- Network interface discovery using `psutil`.
- IPv4, IPv6, and MAC address identification.
- Network interface status, speed, MTU, and duplex information.
- Network traffic monitoring for individual interfaces.
- Conversion of transmitted and received data from bytes to MB.

**Concepts learned:** Python modules, functions, dictionaries, loops, network interfaces, and system information retrieval.

### Day 2: Live Wi-Fi Connection Information

**File:** `wifi_ap_evaluator.py`

**Features:**

- Retrieves actual Wi-Fi connection information from the Windows system.
- Uses the Windows `netsh wlan show interfaces` command.
- Executes system commands using Python's `subprocess` module.
- Parses command-line output into a structured Python dictionary.
- Extracts SSID, band, channel, security, cipher, signal strength, RSSI, and connection rates.
- Converts numeric Wi-Fi parameters into appropriate Python data types.
- Displays both the original Windows report and structured Wi-Fi information.

**Concepts learned:** Python strings, dictionaries, integers, floats, loops, conditional statements, string methods, functions, and command execution using `subprocess`.

**Note:** This script is designed for Windows systems and requires an active Wi-Fi interface. It reads the current connection information; it does not configure or test a router.

### Day 3: Wi-Fi Connection Analyzer

**File:** `wifi_connection_analyzer.py`

**Features:**

- Retrieves Wi-Fi interface information using the Windows `netsh wlan show interfaces` command.
- Executes system commands and captures their output using Python's `subprocess` module.
- Parses command-line output and organizes Wi-Fi information into structured dictionaries.
- Extracts adapter details, MAC address, connection state, SSID, BSSID, radio type, authentication, cipher, channel, signal strength, and receive/transmit rates.
- Identifies the connected Wi-Fi interface when multiple interfaces are available.
- Converts channel and signal values into integers and connection rates into floating-point numbers.
- Analyzes connection status and displays the connected network information.
- Evaluates signal strength using basic categories: Excellent, Good, Fair, and Weak.
- Identifies WPA2 and WPA3 authentication methods.
- Displays receive and transmit link rates.
- Generates a warning when the reported signal strength is below the defined threshold.
- Handles command execution errors and unavailable Wi-Fi information.

**Concepts learned:** Python functions, dictionaries, loops, conditional statements, exception handling, `try-except`, `return`, `break`, dictionary methods (`.get()` and `.items()`), string methods, type conversion, and system command execution using `subprocess`.

**Note:** This script is designed for Windows systems and analyzes the currently available Wi-Fi connection information. Signal-strength categories and warning thresholds are basic project-level evaluation rules, not official Wi-Fi certification criteria. Receive and transmit rates represent reported Wi-Fi link rates, not actual internet throughput.

## Technologies Used

- Python 3.12
- Windows 11
- `psutil`
- `subprocess`
- `socket`
- `platform`
- Windows `netsh` utility

## Project Structure

```text
wlan-automation-python/
│
├── wlan_network_inventory.py
├── wifi_ap_evaluator.py
├── wifi_connection_analyzer.py
├── README.md
└── .gitignore
```

## How to Run

### Prerequisites

- Python 3.12 or compatible Python 3 version.
- Windows operating system for the Day 2 and Day 3 Wi-Fi information scripts.
- An available Wi-Fi interface for connection information and analysis.

### Install dependencies

```bash
python -m pip install psutil
```

### Run Day 1

```bash
python wlan_network_inventory.py
```

### Run Day 2

```bash
python wifi_ap_evaluator.py
```

### Run Day 3

```bash
python wifi_connection_analyzer.py
```


## Day 4: Wi-Fi Network Diagnostics Using Python

### Overview

For Day 4, I developed a Python-based network diagnostics script to check gateway connectivity, internet reachability, packet loss, and DNS resolution.

The script uses Windows networking commands and Python modules to collect network information, execute connectivity tests, analyze ping results, and display PASS/FAIL statuses.

### Script

`wifi_network_diagnostics.py`

### Features

- **Default Gateway Discovery:** Uses `ipconfig` to identify the default gateway IP address.
- **Gateway Connectivity Test:** Sends 10 ICMP ping requests to the default gateway.
- **Packet Statistics:** Extracts packets sent, received, lost, and packet loss percentage using Regular Expressions.
- **Latency Information:** Displays Windows ping output, including minimum, maximum, and average response times.
- **Internet Connectivity Test:** Sends 4 ping requests to Google's public DNS IP address (`8.8.8.8`).
- **DNS Resolution Test:** Uses Python's `socket` module to resolve `google.com` into an IP address.
- **PASS/FAIL Reporting:** Displays test results based on connectivity and packet loss.
- **Error Handling:** Handles missing commands, network configuration errors, and DNS resolution failures.

### Technologies and Python Concepts

- Python 3
- `subprocess` module
- `re` module (Regular Expressions)
- `socket` module
- Functions and conditional statements
- Exception handling
- Command-line output parsing

### How to Run

1. Open the project folder in VS Code or Command Prompt.
2. Run the following command:

```bash
python wifi_network_diagnostics.py
```

3. Review the gateway, internet connectivity, packet statistics, and DNS test results.

---

### Test Scenarios and Results

I performed two test scenarios to verify the script's behaviour under different network conditions.

#### Scenario 1: Successful Network Connectivity

**Test setup:** Ran the script while the network connection was available.

**Observed results:**

| Test | Result | Observation |
|---|---|---|
| Gateway Connectivity | PASS | 10 packets received, 0% loss |
| Internet Connectivity | PASS | 4 packets received, 0% loss |
| DNS Resolution | PASS | `google.com` resolved successfully |

**Gateway packet statistics:**

```text
Packets Sent: 10
Packets Received: 10
Packets Lost: 0
Packet Loss: 0%
Gateway Test: PASS
```

**Internet test:**

```text
Internet Test: PASS
```

**DNS test:**

```text
Domain Name: google.com
Resolved IP: 142.251.222.174
DNS Test: PASS
```

**Result:** All three tests passed, confirming successful gateway communication, external IP reachability, and DNS resolution during this test.

#### Scenario 2: Network Connectivity Failure

**Test setup:** I turned off the internet/network connection and ran the script again to observe how it handled connectivity failures.

**Observed results:**

| Test | Result | Observation |
|---|---|---|
| Gateway Connectivity | FAIL | 4 packets received, 6 lost |
| Internet Connectivity | FAIL | 4 packets lost, 100% loss |
| DNS Resolution | FAIL | Domain name could not be resolved |

**Gateway packet statistics:**

```text
Packets Sent: 10
Packets Received: 4
Packets Lost: 6
Packet Loss: 60%
Gateway Test: FAIL
```

**Internet test:**

```text
Internet Test: FAIL
```

**DNS test:**

```text
DNS Test: FAIL
Unable to resolve domain name.
```

**Additional observation:**

During the gateway test, the first four ping requests received replies. The remaining six requests displayed timeout and `General failure` messages.

This indicates that local network communication was also interrupted during the test. A WAN-only internet outage would normally leave the local gateway reachable, so the gateway packet loss suggests that the local connection or network interface was affected as well.

**Result:** The script successfully detected packet loss, failed external connectivity, and DNS resolution failure.

---

### Key Learnings

Through this exercise, I practised:

1. Executing Windows networking commands through Python's `subprocess` module.
2. Extracting useful information from command-line output using Regular Expressions.
3. Understanding packet transmission, packet loss, and latency statistics.
4. Testing local gateway connectivity separately from external internet reachability.
5. Performing DNS resolution using Python's `socket` module.
6. Implementing basic PASS/FAIL validation and exception handling.

### Future Improvements

- Identify the active Wi-Fi adapter when multiple network interfaces are present.
- Add latency threshold-based validation.
- Generate a consolidated network health report.
- Save diagnostic results to a log file.
- Extend connectivity testing to additional network destinations.

**Day 4 Outcome:** Successfully developed a Python network diagnostics script capable of checking gateway connectivity, packet loss, internet reachability, and DNS resolution under successful and failed network conditions.


## Project Status

Currently under development.

New Python exercises and practical WLAN automation projects will be added as I progress towards building skills in Wi-Fi Automation Testing.

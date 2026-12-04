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

## Project Status

Currently under development.

New Python exercises and practical WLAN automation projects will be added as I progress towards building skills in Wi-Fi Automation Testing.

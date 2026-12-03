# WLAN Automation Using Python

A hands-on Python project focused on learning Wi-Fi testing, WLAN automation, network monitoring, and practical networking concepts.

This repository documents my journey of developing Python skills for Wi-Fi Automation Testing through daily exercises and practical mini-projects.

## Project Overview

The project covers practical implementations of:

- Network interface discovery and monitoring.
- Wi-Fi connection information retrieval.
- Python-based network data collection.
- WLAN testing concepts and automation fundamentals.
- Gradually developing reusable Wi-Fi testing scripts.

## Day-wise Projects

### Day 1: Network Interface Inventory

**File:** `wlan_network_inventory.py`

Features:
- Operating system and Python version detection.
- Network interface discovery using `psutil`.
- IPv4, IPv6, and MAC address identification.
- Network interface status, speed, MTU, and duplex information.
- Network traffic monitoring for individual interfaces.
- Conversion of transmitted and received data from bytes to MB.

**Concepts learned:** Python modules, functions, dictionaries, loops, network interfaces, and system information retrieval.

### Day 2: Live Wi-Fi Connection Information

**File:** `wifi_ap_evaluator.py`

Features:
- Retrieves actual Wi-Fi connection information from the Windows system.
- Uses the Windows `netsh wlan show interfaces` command.
- Executes system commands using Python's `subprocess` module.
- Parses command-line output into a structured Python dictionary.
- Extracts SSID, band, channel, security, cipher, signal strength, RSSI, and connection rates.
- Converts numeric Wi-Fi parameters into appropriate Python data types.
- Displays both the original Windows report and structured Wi-Fi information.

**Concepts learned:** Python strings, dictionaries, integers, floats, loops, conditional statements, string methods, functions, and command execution using `subprocess`.

**Note:** This script is designed for Windows systems and requires an active Wi-Fi interface. It reads the current connection information; it does not configure or test a router.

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
├── README.md
└── .gitignore
```

## How to Run

### Prerequisites

- Python 3.12 or compatible Python 3 version.
- Windows operating system for the Day 2 Wi-Fi information script.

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

## Project Status

Currently under development.

New Python exercises and practical WLAN automation projects will be added as I progress towards building skills in Wi-Fi Automation Testing.

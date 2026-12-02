
# WLAN Automation Using Python

A hands-on Python project focused on learning WLAN automation, network interface discovery, and network monitoring.

## Project Overview

This project explores Python-based network automation through practical implementations of networking concepts and system-level network information retrieval.

It is being developed as part of a structured learning journey towards Wi-Fi Automation Testing.

## Current Features

- Operating system and Python version detection.
- Network interface discovery using `psutil`.
- IPv4, IPv6, and MAC address identification.
- Network interface status, speed, MTU, and duplex information.
- Network traffic monitoring for individual interfaces.
- Conversion of transmitted and received data from bytes to MB.

## Technologies Used

- Python 3.12
- psutil
- socket
- platform
- Windows 11

## Project Structure

```text
wlan-automation-python/
│
├── wlan_network_inventory.py
├── README.md
└── .gitignore
```

## How to Run

1. Clone this repository.
2. Install the required dependency:

   `python -m pip install psutil`

3. Run the script:

   `python wlan_network_inventory.py`

## Project Status

Currently under development. More Python-based WLAN testing and network automation exercises will be added as the project progresses.

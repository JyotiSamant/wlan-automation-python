
# =============================================================
# WLAN Network Inventory
# Purpose: Discover network interfaces and collect system-level
#          network information for WLAN testing.
#
# Features:
# - Display operating system and Python version information.
# - Retrieve network interface details using psutil.
# - Identify IPv4, IPv6 and MAC addresses.
# - Display interface status, speed, MTU and duplex mode.
# - Monitor network traffic statistics per interface.
# - Convert transmitted and received bytes into MB.
# =============================================================

import netifaces  # Third-party: read network interface names & addresses
import psutil     # Third-party: read system and network I/O stats
import platform   # Built-in: tells us which OS we're running on
import socket  # Built-in: provides networking functionality and IP address family identification.

def get_system_info():
    """Print basic system info."""
    print("=" * 85)
    print(" System Check")
    print("=" * 85)

    os_name = platform.system()
    python_version = platform.python_version()
    print(f"  Operating System : {os_name} {platform.release()}")
    print(f"  Python Version   : {python_version}")
    print("=" * 85)


def list_network_interfaces():

    print("\n[+] Network Interfaces and Addresses:")
    print("=" * 85)

    # Retrieve IP and MAC address information for network interfaces.
    interfaces = psutil.net_if_addrs()

    # Retrieve interface statistics, including status, speed, duplex mode and MTU.
    interface_stats = psutil.net_if_stats()

    for interface_name, addresses in interfaces.items():

        print(f"\nInterface Name : {interface_name}")

        # Retrieve the current status and statistics of the interface.
        stats = interface_stats.get(interface_name)

        if stats:
            print(f"Status         : {'UP' if stats.isup else 'DOWN'}")
            print(f"Speed          : {stats.speed} Mbps")
            print(f"MTU            : {stats.mtu}")
            duplex_map ={
                            0: "UNKNOWN",
                            1: "HALF",
                            2: "FULL"
                         }
            print(f"Duplex         : {duplex_map.get(stats.duplex, 'UNKNOWN')}") # Return UNKNOWN if the duplex value is not found in the mapping.

        # Identify address types using their address family:
        # socket.AF_INET  : IPv4 address
        # socket.AF_INET6 : IPv6 address
        # psutil.AF_LINK  : Link-layer address (MAC)

        for address in addresses:

            if address.family == socket.AF_INET:
                print(f"IPv4 Address   : {address.address}")

            elif address.family == socket.AF_INET6:
                print(f"IPv6 Address   : {address.address}")

            elif address.family == psutil.AF_LINK:
                print(f"MAC Address    : {address.address}")

        print("-" * 85)


def check_network_stats():
    """Display network traffic statistics."""

    print("\n[+] Network Statistics:")
    print("-" * 85)

    # Retrieve network I/O counters for each network interface.
    # pernic=True returns statistics separately for every interface.
    net_stats = psutil.net_io_counters(pernic=True)

    for iface_name, stats in net_stats.items():

        # Convert transmitted and received bytes into megabytes (MB).
        sent_mb = stats.bytes_sent / (1024 * 1024)
        recv_mb = stats.bytes_recv / (1024 * 1024)

        print(
            f"  {iface_name:<38} | "
            f"Sent: {sent_mb:>10.2f} MB | "
            f"Recv: {recv_mb:>10.2f} MB"
            )

    print("-" * 85)


# Main execution guard:
# __name__ is a special built-in Python variable.
#
# When this file is executed directly, Python assigns
# "__main__" to __name__.
#
# When this file is imported into another Python file,
# __name__ contains the module name instead.
#
# This condition ensures that the functions below are
# executed only when this file is run directly.

if __name__ == "__main__":

    get_system_info()
    list_network_interfaces()
    check_network_stats()

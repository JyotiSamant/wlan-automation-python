
import subprocess  # Built-in: executes Windows commands and captures their output.


def get_live_wifi_data():
    """
    Retrieve actual Wi-Fi connection details from Windows.

    Returns:
        tuple: Raw Windows output and structured Wi-Fi dictionary.
    """

    # Execute Windows netsh command to retrieve all Wi-Fi interface details.
    # text=True returns the output as a readable string.
    wifi_info = subprocess.check_output(
        ["netsh", "wlan", "show", "interfaces"],
        text=True
    )

    # Create an empty dictionary to store selected Wi-Fi parameters.
    live_scan = {}

    # Map Windows output labels to Python dictionary keys.
    field_map = {
        "Name": "interface_name",
        "Description": "adapter_description",
        "Interface type": "interface_type",
        "State": "state",
        "SSID": "ssid",
        "AP BSSID": "bssid",
        "Band": "band",
        "Channel": "channel",
        "Network type": "network_type",
        "Radio type": "radio_type",
        "Authentication": "security",
        "Cipher": "cipher",
        "Connection mode": "connection_mode",
        "Receive rate (Mbps)": "receive_rate",
        "Transmit rate (Mbps)": "transmit_rate",
        "Signal": "signal",
        "Rssi": "rssi",
        "Profile": "profile",
        "QoS MSCS Configured": "qos_mscs",
        "QoS Map Configured": "qos_map",
        "QoS Map Allowed by Policy": "qos_map_policy"
    }

    # Read the Windows command output line by line.
    for line in wifi_info.splitlines():

        # Process lines containing a key-value separator.
        if ":" in line:

            # Split only at the first colon.
            key, value = line.split(":", 1)

            # Remove unnecessary whitespace.
            key = key.strip()
            value = value.strip()

            # Store fields that exist in our mapping.
            if key in field_map:
                live_scan[field_map[key]] = value

    # Convert integer-based Wi-Fi parameters.
    for key in ["channel", "signal", "rssi",
                "qos_mscs", "qos_map", "qos_map_policy"]:

        if key in live_scan:
            value = live_scan[key].replace("%", "").strip()
            live_scan[key] = int(value)

    # Convert transmission rates into floating-point numbers.
    for key in ["receive_rate", "transmit_rate"]:

        if key in live_scan:
            live_scan[key] = float(live_scan[key])

    return wifi_info, live_scan


# -------------------------------------------------------------
# MAIN EXECUTION
# -------------------------------------------------------------

# Collect actual Wi-Fi information from the Windows system.
wifi_info, live_scan = get_live_wifi_data()


# -------------------------------------------------------------
# OUTPUT 1: DETAILED WINDOWS WI-FI REPORT
# -------------------------------------------------------------

print("\n[+] Current Wi-Fi Network Details:")
print("-" * 85)

# Display the complete original Windows output.
# This preserves fields not included in our Python dictionary.
print(wifi_info)


# -------------------------------------------------------------
# OUTPUT 2: STRUCTURED PYTHON WI-FI DATA
# -------------------------------------------------------------

print("\n[+] Structured Wi-Fi Data:")
print("-" * 85)

# Display selected Wi-Fi parameters stored in the dictionary.
for key, value in live_scan.items():
    print(f"{key:<25}: {value}")

print("-" * 85)

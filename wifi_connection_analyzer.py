
"""
Project: Wi-Fi Connection Analyzer
Day: 3 - Python Programming for WLAN Automation

Purpose:
    Collect actual Wi-Fi interface information from a Windows system,
    extract relevant details, convert data into appropriate types,
    and analyse the active Wi-Fi connection.

Data Source:
    Windows Command: netsh wlan show interfaces

Python Concepts:
    1. Importing modules
    2. Functions and return values
    3. Lists and dictionaries
    4. For loops
    5. If, elif and else statements
    6. Comparison and logical operators
    7. String methods
    8. Type conversion
    9. Exception handling
    10. Subprocess module
"""


# Import subprocess to execute Windows system commands from Python.
import subprocess


# --------------------------------------------------
# STEP 1: Get actual Wi-Fi details from Windows
# --------------------------------------------------

def get_wifi_details():
    """
    Execute the Windows netsh command and extract Wi-Fi interface details.

    Returns:
        A list of dictionaries, where each dictionary contains
        information about one Wi-Fi interface.
    """

    try:
        # subprocess.run() executes an external system command.
        # The command retrieves information about wireless interfaces.
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],

            # capture_output=True captures both standard output and errors.
            capture_output=True,

            # text=True returns command output as a string instead of bytes.
            text=True,

            # check=True raises an exception if the command fails.
            check=True
        )

        # Store the command's standard output in a variable.
        output = result.stdout

    except FileNotFoundError:
        # This exception occurs if Windows cannot locate the netsh command.
        print("Error: Windows netsh command was not found.")
        return []

    except subprocess.CalledProcessError:
        # This exception occurs if the command executes but returns an error.
        print("Error: Unable to retrieve Wi-Fi information.")
        return []

    # Map the field names from netsh output to readable dictionary keys.
    # Dictionary keys are the original field names.
    # Dictionary values are the names we want to use in Python.
    field_names = {
        "name": "Adapter Name",
        "description": "Adapter Description",
        "physical address": "MAC Address",
        "state": "State",
        "ssid": "SSID",
        "bssid": "BSSID",
        "radio type": "Radio Type",
        "authentication": "Authentication",
        "cipher": "Cipher",
        "channel": "Channel",
        "receive rate (mbps)": "Receive Rate",
        "transmit rate (mbps)": "Transmit Rate",
        "signal": "Signal"
    }

    # List to store information about all detected Wi-Fi interfaces.
    interfaces = []

    # Temporary dictionary for the interface currently being processed.
    # None means that no interface has been started yet.
    current_interface = None

    # splitlines() separates the command output into individual lines.
    # The for loop processes one line at a time.
    for line in output.splitlines():

        # Ignore lines that do not contain a colon.
        # netsh fields generally follow the format: Field Name : Value
        if ":" not in line:
            continue

        # Split each line into its field name and field value.
        # maxsplit=1 ensures that only the first colon is used.
        key, value = line.strip().split(":", 1)

        # Remove extra spaces and convert the field name to lowercase.
        # This makes matching field names easier and case-insensitive.
        key = key.strip().lower()

        # Remove unnecessary spaces from the field value.
        value = value.strip()

        # A new Wi-Fi interface begins when the field name is "name".
        if key == "name":

            # Create a new dictionary for the interface.
            current_interface = {
                "Adapter Name": value
            }

            # Add the new interface dictionary to the interfaces list.
            interfaces.append(current_interface)

            # Skip the remaining statements and process the next line.
            continue

        # Check whether the current field exists in our field mapping.
        if key in field_names:

            # If no interface dictionary exists yet, create one.
            if current_interface is None:
                current_interface = {}
                interfaces.append(current_interface)

            # Store the extracted value using its readable field name.
            current_interface[field_names[key]] = value

    # Return the completed list of interface dictionaries.
    return interfaces


# --------------------------------------------------
# STEP 2: Convert values into appropriate data types
# --------------------------------------------------

def convert_wifi_data(wifi_data):
    """
    Convert numerical Wi-Fi information from strings into numeric types.

    Channel and Signal are converted to integers.
    Receive Rate and Transmit Rate are converted to floats.

    If conversion fails, the value is set to None.
    """

    # Channel and Signal are expected to be whole numbers.
    for key in ["Channel", "Signal"]:

        # get() retrieves the dictionary value.
        # If the key does not exist, it returns None.
        value = wifi_data.get(key)

        # Only attempt conversion when a value is available.
        if value:

            try:
                # Remove the percentage symbol from Signal, if present.
                # strip() removes any remaining spaces.
                # int() converts the resulting string into an integer.
                wifi_data[key] = int(value.replace("%", "").strip())

            except ValueError:
                # ValueError occurs if the string cannot be converted to int.
                # None represents unavailable or invalid numerical data.
                wifi_data[key] = None

    # Receive Rate and Transmit Rate may contain decimal values.
    for key in ["Receive Rate", "Transmit Rate"]:

        value = wifi_data.get(key)

        if value:

            try:
                # float() converts a numerical string into a decimal number.
                wifi_data[key] = float(value)

            except ValueError:
                # Store None if the value cannot be converted.
                wifi_data[key] = None

    # Return the updated dictionary after type conversion.
    return wifi_data


# --------------------------------------------------
# STEP 3: Analyse the Wi-Fi connection
# --------------------------------------------------

def analyse_wifi_connection(wifi_data):
    """
    Display Wi-Fi interface details and evaluate connection conditions.

    The function checks:
        1. Whether the device is connected.
        2. Signal quality based on example thresholds.
        3. Authentication type.
        4. Receive and transmit link rates.
        5. Whether a low-signal warning is required.
    """

    print("\n========== WIFI CONNECTION ANALYSIS ==========")

    # items() returns dictionary key-value pairs.
    # The loop displays every extracted Wi-Fi parameter.
    for key, value in wifi_data.items():
        print(f"{key}: {value}")

    print("\n========== CONNECTION ASSESSMENT ==========")

    # Retrieve the connection state and convert it to lowercase.
    # This makes the comparison independent of letter case.
    state = wifi_data.get("State", "").lower()

    # Retrieve the connected network name.
    ssid = wifi_data.get("SSID", "")

    # Retrieve the signal value.
    signal = wifi_data.get("Signal")

    # Convert authentication information to uppercase
    # to simplify security comparisons.
    authentication = wifi_data.get("Authentication", "").upper()

    # Check whether the interface is connected AND an SSID is available.
    # Both conditions must be True for the complete condition to pass.
    if state == "connected" and ssid:

        print("Connection Status: CONNECTED")
        print(f"Connected Network: {ssid}")

        # ------------------------------------------
        # Signal quality assessment
        # ------------------------------------------

        # Check whether signal information is available.
        if signal is not None:

            # Signal percentage of 80 or above.
            if signal >= 80:
                print("Signal Quality: Excellent")

            # If the first condition is False, check for 60 or above.
            elif signal >= 60:
                print("Signal Quality: Good")

            # If previous conditions are False, check for 40 or above.
            elif signal >= 40:
                print("Signal Quality: Fair")

            # If none of the above conditions match, signal is below 40.
            else:
                print("Signal Quality: Weak")

        else:
            # This block executes when signal information is unavailable.
            print("Signal Quality: Not available")

        # ------------------------------------------
        # Wi-Fi security assessment
        # ------------------------------------------

        # The 'in' operator checks whether a substring exists in a string.
        if "WPA3" in authentication:
            print("Security Assessment: WPA3 detected")

        elif "WPA2" in authentication:
            print("Security Assessment: WPA2 detected")

        else:
            # This block executes for other or unrecognised authentication types.
            print("Security Assessment: Review authentication type")

        # ------------------------------------------
        # Receive and transmit rate information
        # ------------------------------------------

        # Retrieve the receive and transmit link rates.
        receive_rate = wifi_data.get("Receive Rate")
        transmit_rate = wifi_data.get("Transmit Rate")

        # Check that the receive rate is available before displaying it.
        if receive_rate is not None:
            print(f"Receive Rate: {receive_rate} Mbps")

        # Check that the transmit rate is available before displaying it.
        if transmit_rate is not None:
            print(f"Transmit Rate: {transmit_rate} Mbps")

        # ------------------------------------------
        # Overall signal warning
        # ------------------------------------------

        # The 'and' operator ensures both conditions must be True:
        # 1. Signal information is available.
        # 2. Signal is below the example threshold of 40%.
        if signal is not None and signal < 40:
            print("Warning: Wi-Fi signal is below the example threshold.")

        else:
            print("No low-signal warning detected.")

    else:
        # This block executes if the interface is not connected
        # or the SSID is unavailable.
        print("Connection Status: NOT CONNECTED")
        print("Warning: No active Wi-Fi connection detected.")

    print("\n==============================================")


# --------------------------------------------------
# STEP 4: Main execution
# --------------------------------------------------

def main():
    """
    Main function that controls the execution of the script.

    Execution flow:
        1. Retrieve Wi-Fi interface information.
        2. Identify a connected interface.
        3. Convert numerical values.
        4. Analyse the Wi-Fi connection.
    """

    # Call the function that retrieves Wi-Fi information.
    interfaces = get_wifi_details()

    # Check whether any interface information was retrieved.
    if not interfaces:
        print("No Wi-Fi interface information found.")
        return

    # Variable to store the currently connected Wi-Fi interface.
    connected_interface = None

    # Iterate through all detected Wi-Fi interfaces.
    for interface in interfaces:

        # Check whether the current interface is connected.
        if interface.get("State", "").lower() == "connected":

            # Store the connected interface dictionary.
            connected_interface = interface

            # Stop searching after finding a connected interface.
            break

    # If no connected interface was found, select the first available one.
    if connected_interface is None:
        connected_interface = interfaces[0]

    # Convert numerical values before performing analysis.
    wifi_data = convert_wifi_data(connected_interface)

    # Pass the processed Wi-Fi information to the analysis function.
    analyse_wifi_connection(wifi_data)


# --------------------------------------------------
# STEP 5: Script entry point
# --------------------------------------------------

# This condition checks whether this Python file is being executed directly.
# If imported into another Python file, main() will not run automatically.
if __name__ == "__main__":
    main()

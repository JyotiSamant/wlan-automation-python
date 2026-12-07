
import subprocess
import re
import csv
import time
from datetime import datetime
from pathlib import Path


# 1. Get Wi-Fi Connection Details
def get_wifi_details():

    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True,
            text=True,
            check=True
        )

        details = {}

        for line in result.stdout.splitlines():

            if ":" in line:
                key, value = line.split(":", 1)

                details[key.strip().lower()] = value.strip()

        return details

    except subprocess.CalledProcessError:
        print("Unable to retrieve Wi-Fi information.")

    except FileNotFoundError:
        print("Netsh command not found.")

    return {}


# 2. Get Signal Strength
def get_signal_strength(details):

    signal = details.get("signal", "")

    match = re.search(r"\d+", signal)

    if match:
        return int(match.group())

    return None


# 3. Classify Signal Quality
def classify_signal(signal):

    if signal is None:
        return "Unknown"

    if signal >= 80:
        return "Excellent"

    elif signal >= 60:
        return "Good"

    elif signal >= 40:
        return "Fair"

    else:
        return "Weak"


# 4. Save Monitoring Data to CSV
def save_to_csv(data):

    file_path = Path(__file__).resolve().parent / "wifi_connection_log.csv"

    file_exists = file_path.exists() and file_path.stat().st_size > 0

    with open(file_path, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=data.keys()
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(data)


# 5. Monitor Wi-Fi Connection
def monitor_wifi():

    previous_bssid = None
    first_check = True

    print("========== WIFI CONNECTION MONITOR ==========")
    print("Monitoring started. Press CTRL+C to stop.\n")

    try:

        while True:

            details = get_wifi_details()

            if not details:
                time.sleep(5)
                continue

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            state = details.get("state", "Unknown")
            ssid = details.get("ssid", "Not Connected")
            bssid = details.get("bssid", "Not Available")

            signal = get_signal_strength(details)
            signal_quality = classify_signal(signal)

            channel = details.get("channel", "Unknown")
            radio_type = details.get("radio type", "Unknown")
            authentication = details.get("authentication", "Unknown")

            receive_rate = details.get("receive rate (mbps)", "Unknown")
            transmit_rate = details.get("transmit rate (mbps)", "Unknown")

            event = "Normal"

            if state.lower() == "connected":

                if previous_bssid is None:

                    if first_check:
                        event = "Already connected at start"
                    else:
                        event = "Wi-Fi connected"

                elif bssid != previous_bssid:
                    event = "BSSID changed - Possible roaming"

                previous_bssid = bssid

                if signal is not None and signal < 40:
                    event = event + " | Weak signal"

            else:

                if previous_bssid is not None:
                    event = "Wi-Fi disconnected"
                else:
                    event = "Not connected"

                previous_bssid = None

            first_check = False

            # Display Current Wi-Fi Status
            print("---------------------------------------------")
            print(f"Time: {timestamp}")
            print(f"State: {state}")
            print(f"SSID: {ssid}")
            print(f"BSSID: {bssid}")
            print(f"Signal: {signal}% ({signal_quality})")
            print(f"Channel: {channel}")
            print(f"Radio Type: {radio_type}")
            print(f"Authentication: {authentication}")
            print(f"Receive Rate: {receive_rate} Mbps")
            print(f"Transmit Rate: {transmit_rate} Mbps")
            print(f"Event: {event}")

            # Prepare Data for CSV
            data = {
                "Timestamp": timestamp,
                "State": state,
                "SSID": ssid,
                "BSSID": bssid,
                "Signal_Percent": signal if signal is not None else "",
                "Signal_Quality": signal_quality,
                "Channel": channel,
                "Radio_Type": radio_type,
                "Authentication": authentication,
                "Receive_Rate_Mbps": receive_rate,
                "Transmit_Rate_Mbps": transmit_rate,
                "Event": event
            }

            save_to_csv(data)

            print("Log saved successfully.")

            time.sleep(5)

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")

    print("\n========== MONITORING COMPLETED ==========")


# 6. Main Function
def main():

    monitor_wifi()


if __name__ == "__main__":
    main()

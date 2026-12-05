
import subprocess
import re
import socket


# --------------------------------------------------
# 1. GET DEFAULT GATEWAY
# --------------------------------------------------
def get_default_gateway():

    try:
        # Run ipconfig to retrieve the system's network configuration.
        result = subprocess.run(
            ["ipconfig"],
            capture_output=True,
            text=True,
            check=True
        )

        # Read the command output one line at a time.
        for line in result.stdout.splitlines():

            # Find the line containing the Default Gateway.
            if "Default Gateway" in line:

                # Extract the IP address after the colon.
                gateway = line.split(":")[-1].strip()

                # Return the gateway if an address is available.
                if gateway:
                    return gateway

    except subprocess.CalledProcessError:
        print("Unable to retrieve network configuration.")

    except FileNotFoundError:
        print("ipconfig command not found.")

    return None


# --------------------------------------------------
# 2. ANALYZE GATEWAY PING OUTPUT
# --------------------------------------------------
def analyze_ping_output(output):

    # Search the Windows ping output for packet statistics.
    # The four capture groups represent:
    # Sent packets, Received packets, Lost packets, Loss percentage.
    packet_match = re.search(
        r"Sent\s*=\s*(\d+),\s*Received\s*=\s*(\d+),\s*Lost\s*=\s*(\d+)\s+\((\d+)%",
        output
    )

    if packet_match:

        # Convert the extracted values from strings to integers.
        sent, received, lost, loss_percent = map(
            int, packet_match.groups()
        )

        # Display the additional Python-generated statistics.
        print("\nPacket Statistics")
        print(f"Packets Sent: {sent}")
        print(f"Packets Received: {received}")
        print(f"Packets Lost: {lost}")
        print(f"Packet Loss: {loss_percent}%")

        # Mark the gateway test as PASS only when no packets are lost.
        if lost == 0:
            print("Gateway Test: PASS")
        else:
            print("Gateway Test: FAIL")

    else:
        print("Unable to extract packet statistics.")


# --------------------------------------------------
# 3. TEST GATEWAY CONNECTIVITY
# --------------------------------------------------
def test_gateway_connectivity(gateway):

    try:
        print("\nGateway Connectivity Test Results:\n")

        # Send 10 ping requests to the default gateway.
        result = subprocess.run(
            ["ping", "-n", "10", gateway],
            capture_output=True,
            text=True
        )

        # Display the complete original Windows ping output.
        print(result.stdout)

        # Extract packet statistics and generate a PASS/FAIL result.
        analyze_ping_output(result.stdout)

    except FileNotFoundError:
        print("Ping command not found.")


# --------------------------------------------------
# 4. TEST INTERNET CONNECTIVITY
# --------------------------------------------------
def test_internet_connectivity():

    try:
        print("\nInternet Connectivity Test Results:\n")

        # Ping Google's public DNS IP address to test external reachability.
        result = subprocess.run(
            ["ping", "-n", "4", "8.8.8.8"],
            capture_output=True,
            text=True
        )

        # Display the complete Windows ping output.
        print(result.stdout)

        # A zero return code indicates that at least one ping succeeded.
        if result.returncode == 0:
            print("Internet Test: PASS")
        else:
            print("Internet Test: FAIL")

    except FileNotFoundError:
        print("Ping command not found.")


# --------------------------------------------------
# 5. TEST DNS RESOLUTION
# --------------------------------------------------
def test_dns_resolution():

    print("\nDNS Resolution Test Results:\n")

    try:
        # Resolve the domain name into an IP address using DNS.
        ip_address = socket.gethostbyname("google.com")

        print("Domain Name: google.com")
        print(f"Resolved IP: {ip_address}")
        print("DNS Test: PASS")

    except socket.gaierror:
        # This exception occurs when the domain cannot be resolved.
        print("DNS Test: FAIL")
        print("Unable to resolve domain name.")


# --------------------------------------------------
# 6. MAIN FUNCTION
# --------------------------------------------------
def main():

    print("========== WIFI NETWORK DIAGNOSTICS ==========")

    # Step 1: Discover the default gateway.
    gateway = get_default_gateway()

    if gateway:
        print(f"Default Gateway: {gateway}")

        # Step 2: Check connectivity to the local gateway.
        test_gateway_connectivity(gateway)

    else:
        print("Gateway Test: FAIL")
        print("No default gateway found.")

    # Step 3: Check external IP connectivity.
    test_internet_connectivity()

    # Step 4: Check domain name resolution.
    test_dns_resolution()

    print("\n========== DIAGNOSTICS COMPLETED ==========")


# Execute main() only when this Python file is run directly.
if __name__ == "__main__":
    main()

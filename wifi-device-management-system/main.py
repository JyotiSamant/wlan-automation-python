from abc import ABC, abstractmethod


# ==========================================================
# PARENT CLASS: WifiDevice
# ==========================================================

class WifiDevice(ABC):
    # Class attribute shared by all Wi-Fi device objects.
    device_count = 0

    def __init__(self, brand, ssid, signal_strength):
        self.brand = brand
        self.ssid = ssid

        # Validate initial signal strength through the property setter.
        self.signal_strength = signal_strength

        # Count only successfully initialized devices.
        WifiDevice.device_count += 1

    def get_device_info(self):
        """Return common information about the current Wi-Fi device."""
        return (
            f"Brand: {self.brand}, "
            f"SSID: {self.ssid}, "
            f"Signal Strength: {self.signal_strength}%"
        )

    @abstractmethod
    def connect(self):
        """Require each concrete device class to implement connection behaviour."""
        pass

    @property
    def signal_strength(self):
        """Return the encapsulated signal-strength value."""
        return self.__signal_strength

    @signal_strength.setter
    def signal_strength(self, new_signal):
        """Validate signal strength before storing it."""
        # bool is a subclass of int in Python, so reject it explicitly.
        if isinstance(new_signal, bool):
            raise ValueError(
                "Signal strength must be a number between 0 and 100"
            )

        if not isinstance(new_signal, (int, float)):
            raise ValueError(
                "Signal strength must be a number between 0 and 100"
            )

        if 0 <= new_signal <= 100:
            self.__signal_strength = new_signal
        else:
            raise ValueError(
                "Signal strength must be a number between 0 and 100"
            )


# ==========================================================
# CHILD CLASS 1: WifiRouter
# ==========================================================

class WifiRouter(WifiDevice):
    def __init__(self, brand, ssid, signal_strength, security):
        # Initialize common attributes through the parent constructor.
        super().__init__(brand, ssid, signal_strength)

        # Router-specific attribute.
        self.security = security

    def connect(self):
        """Return the router-specific connection result."""
        return (
            f"Router connected securely to {self.ssid} "
            f"using {self.security}"
        )


# ==========================================================
# CHILD CLASS 2: WifiAdapter
# ==========================================================

class WifiAdapter(WifiDevice):
    def __init__(self, brand, ssid, signal_strength):
        # Reuse the parent constructor for common attributes.
        super().__init__(brand, ssid, signal_strength)

    def connect(self):
        """Return the adapter-specific connection result."""
        return f"Wi-Fi Adapter connected to {self.ssid}"


# ==========================================================
# MAIN PROGRAM: OBJECT CREATION
# ==========================================================

# Create a router object.
router = WifiRouter(
    "TP-Link",
    "Home_WiFi",
    85,
    "WPA3"
)

# Create an adapter object.
adapter = WifiAdapter(
    "Netgear",
    "Office_WiFi",
    75
)


# ==========================================================
# TEST 1: DISPLAY DEVICE INFORMATION
# ==========================================================

print("=== Router Information ===")
print(router.get_device_info())

print("\n=== Adapter Information ===")
print(adapter.get_device_info())


# ==========================================================
# TEST 2: INDIVIDUAL CONNECTION METHOD CALLS
# ==========================================================

# Call connect() separately to observe each child implementation.
print("\n=== Individual Connection Results ===")
print(router.connect())
print(adapter.connect())


# ==========================================================
# TEST 3: CLASS ATTRIBUTE VALIDATION
# ==========================================================

print("\nTotal Devices:", WifiDevice.device_count)


# ==========================================================
# TEST 4: POLYMORPHISM
# ==========================================================

# Store different child-class objects in one list.
devices = [router, adapter]

print("\n=== Polymorphism: Device Connections ===")

# The same method call executes a different implementation
# depending on the actual object.
for device in devices:
    print(device.connect())


# ==========================================================
# TEST 5: SIGNAL STRENGTH VALIDATION
# ==========================================================

print("\n=== Signal Strength Validation ===")

# Valid signal-strength update.
router.signal_strength = 65
print("Updated Router Signal:", router.signal_strength)

# Invalid router signal-strength update.
try:
    router.signal_strength = 150
except ValueError as error:
    print("Validation Error:", error)

# Verify that the previous valid value remains unchanged.
print("Router Signal After Invalid Update:", router.signal_strength)

# Negative signal-strength update.
try:
    adapter.signal_strength = -10
except ValueError as error:
    print("Validation Error:", error)

# Verify that the adapter's previous value remains unchanged.
print("Adapter Signal After Invalid Update:", adapter.signal_strength)


# ==========================================================
# TEST 6: DEVICE COUNT VALIDATION
# ==========================================================

print("\n=== Device Count Validation ===")

print("Initial Device Count:", WifiDevice.device_count)

# Create another device with valid signal strength.
new_adapter = WifiAdapter(
    "D-Link",
    "Guest_WiFi",
    90
)

print("After Valid Device Creation:", WifiDevice.device_count)

# Invalid device creation must not increment the device count.
try:
    invalid_adapter = WifiAdapter(
        "ASUS",
        "Invalid_WiFi",
        150
    )
except ValueError as error:
    print("Device Creation Error:", error)

print("After Invalid Device Creation:", WifiDevice.device_count)

# Updating an existing object must not increment device count.
router.signal_strength = 80
print("After Updating Existing Device:", WifiDevice.device_count)


# ==========================================================
# TEST 7: BOUNDARY VALUE ANALYSIS
# ==========================================================

print("\n=== Final Boundary Testing ===")

# Minimum valid boundary value (0).
minimum_device = WifiAdapter("Test", "Min_WiFi", 0)
print("TC06: Minimum Signal Accepted:", minimum_device.signal_strength)

# Maximum valid boundary value (100).
maximum_device = WifiAdapter("Test", "Max_WiFi", 100)
print("TC07: Maximum Signal Accepted:", maximum_device.signal_strength)

# Value below the minimum boundary.
try:
    WifiAdapter("Test", "Invalid_WiFi", -1)
except ValueError as error:
    print("TC08: PASS -", error)

# Value above the maximum boundary.
try:
    WifiAdapter("Test", "Invalid_WiFi", 101)
except ValueError as error:
    print("TC09: PASS -", error)


# ==========================================================
# TEST 8: DATA TYPE VALIDATION
# ==========================================================

print("\n=== Signal Strength Data Type Testing ===")

# Numeric strings must be rejected.
try:
    WifiAdapter("Test", "String_WiFi", "85")
except ValueError as error:
    print("TC10: PASS -", error)

# Boolean values must be rejected.
try:
    WifiAdapter("Test", "Boolean_WiFi", True)
except ValueError as error:
    print("TC11: PASS -", error)


# ==========================================================
# TEST 9: ABSTRACT CLASS VALIDATION
# ==========================================================

print("\n=== Abstract Class Validation ===")

# An abstract parent class cannot be instantiated directly.
try:
    device = WifiDevice("Test", "Test_WiFi", 80)
except TypeError as error:
    print("TC12: PASS - Abstract class cannot be instantiated")
    print("Reason:", error)


# ==========================================================
# FINAL PROJECT SUMMARY
# ==========================================================

print("\n=== Final Project Summary ===")
print("Total Successfully Created Devices:", WifiDevice.device_count)

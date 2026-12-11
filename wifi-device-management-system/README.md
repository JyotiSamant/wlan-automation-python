# Wi-Fi Device Management System

A Python object-oriented programming (OOP) project that models different Wi-Fi device types and demonstrates reusable device behaviour, signal-strength validation, exception handling, and QA-style test scenarios.

This project is maintained as a separate learning project inside the [`wlan-automation-python`](https://github.com/JyotiSamant/wlan-automation-python) repository. It is separate from the repository's WLAN automation scripts.

## Project objectives

- Model common Wi-Fi device properties using a parent class.
- Implement router and Wi-Fi adapter types through inheritance.
- Enforce a common connection interface using an abstract method.
- Demonstrate encapsulation with a private signal-strength attribute and a property getter/setter.
- Validate initial and updated signal-strength values.
- Demonstrate method overriding and runtime polymorphism.
- Track successfully initialized devices with a class attribute.
- Exercise positive, negative, boundary-value, and data-type validation scenarios.

## Project structure

```text
wifi-device-management-system/
├── main.py
├── README.md
├── .gitignore
└── outputs/
    └── sample_output.txt
```

## OOP concepts demonstrated

| Concept | Implementation |
|---|---|
| Class and objects | `WifiDevice`, `WifiRouter`, `WifiAdapter` and their instances |
| Constructor | `__init__()` initializes device attributes |
| `self` | Refers to the current instance |
| Class attribute | `device_count` tracks successfully initialized devices |
| Instance attributes | `brand`, `ssid`, `security` |
| Encapsulation | `__signal_strength` stores the internal signal value |
| Property getter/setter | `signal_strength` provides controlled access and validation |
| Abstraction | `WifiDevice` inherits from `ABC` and declares abstract `connect()` |
| Inheritance | `WifiRouter` and `WifiAdapter` inherit from `WifiDevice` |
| `super()` | Child constructors reuse the parent constructor |
| Method overriding | Each child class implements its own `connect()` |
| Polymorphism | A common loop invokes `connect()` on different device objects |
| Exception handling | `try`/`except` handles invalid values and abstract-class instantiation |

## Signal-strength validation

The `signal_strength` property accepts integer and floating-point values in the inclusive range 0 to 100.

It rejects:
- Values below 0 or above 100.
- Numeric strings such as `"85"`.
- Boolean values such as `True` and `False`.

The setter validates the initial value during object construction as well as later updates. The device counter is incremented only after successful signal-strength validation and initialization.

An invalid update raises `ValueError`. The previously stored valid signal-strength value remains unchanged.

## Test scenarios

The script includes these QA-style checks:

| Scenario | Expected behaviour |
|---|---|
| Create router and adapter | Both objects initialize successfully |
| Read device information | Common device details are returned |
| Connect router and adapter | Each class returns its own connection message |
| Call `connect()` through a shared list | Runtime polymorphism selects the correct implementation |
| Update signal with a valid value | New value is stored |
| Update signal with an invalid value | `ValueError`; previous value remains unchanged |
| Create a device with invalid signal | Initialization fails and device count does not increase |
| Signal strength 0 and 100 | Both boundary values are accepted |
| Signal strength -1 and 101 | Both values are rejected |
| Signal strength `"85"` and `True` | Both invalid data types are rejected |
| Instantiate `WifiDevice` directly | `TypeError` because the abstract method is not implemented |

The test labels TC06–TC12 appear in the boundary, data-type, and abstract-class sections of the script. Earlier validation scenarios are also exercised in the preceding sections.

## Requirements

- Python 3.10 or later recommended.
- No third-party packages are required. The project uses Python's built-in `abc` module.

## Run the project

Open a terminal in the `wifi-device-management-system` directory and run:

```bash
python main.py
```

On Windows, if Python is launched through the Python launcher:

```powershell
py main.py
```

To save the output to a text file from PowerShell:

```powershell
python main.py | Tee-Object -FilePath outputs/sample_output.txt
```

A reference execution is available in [`outputs/sample_output.txt`](outputs/sample_output.txt).

## Learning outcomes

This project provides hands-on practice with Python OOP and QA-oriented validation. It is a learning and portfolio project, not a production Wi-Fi connection utility: the connection methods return illustrative status messages and do not connect to physical routers or adapters.

## Author

**Jyoti Samant**

- GitHub profile: https://github.com/JyotiSamant
- Parent repository: https://github.com/JyotiSamant/wlan-automation-python

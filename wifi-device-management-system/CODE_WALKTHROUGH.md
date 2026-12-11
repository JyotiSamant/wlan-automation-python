# Wi-Fi Device Management System

## Detailed Code Walkthrough and Python OOP Learning Guide

This document explains the implementation of the **Wi-Fi Device
Management System** project. It is intended to be read alongside
`main.py`.

The goal is not only to describe what each line does, but also to
explain how Python executes it, why the design is useful, and how the
same ideas apply to QA automation.

------------------------------------------------------------------------

## 1. Project overview

The program models two types of Wi-Fi devices:

-   A **Wi-Fi router**, which has a brand, SSID, signal strength, and
    security type.
-   A **Wi-Fi adapter**, which has a brand, SSID, and signal strength.

Both devices share common information and behaviour. The project
therefore uses a parent class, `WifiDevice`, and two child classes,
`WifiRouter` and `WifiAdapter`.

The implementation demonstrates:

-   Classes and objects
-   Constructors and `self`
-   Instance attributes and class attributes
-   Encapsulation and name mangling
-   Getters, setters, and properties
-   Inheritance and `super()`
-   Method overriding and polymorphism
-   Abstraction and abstract base classes
-   Input validation and exception handling
-   Boundary-value and negative testing

### Why this project is relevant to QA

A test automation program often needs to represent different devices or
test targets that share some operations but implement them differently.
A common parent class can hold shared information, while child classes
provide device-specific behaviour.

The project also validates input and object state. This is closely
related to testing configuration data, telemetry, signal measurements,
and device-management APIs.

------------------------------------------------------------------------

## 2. Project structure

``` text
wifi-device-management-system/
├── main.py
├── README.md
├── CODE_WALKTHROUGH.md
├── .gitignore
└── outputs/
    └── sample_output.txt
```

  -----------------------------------------------------------------------
  File                                Purpose
  ----------------------------------- -----------------------------------
  `main.py`                           Contains the classes, object
                                      creation, validation, and
                                      demonstration tests.

  `README.md`                         Introduces the project and explains
                                      how to run it.

  `CODE_WALKTHROUGH.md`               Explains the implementation and OOP
                                      concepts in depth.

  `.gitignore`                        Excludes generated or unnecessary
                                      files from Git.

  `outputs/sample_output.txt`         Stores a sample of the program's
                                      terminal output.
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 3. Importing the tools needed for abstraction

``` python
from abc import ABC, abstractmethod
```

Python's built-in `abc` module provides tools for creating abstract base
classes.

-   `ABC` is the base class used to mark another class as an abstract
    base class.
-   `abstractmethod` is a decorator used to declare a method that
    concrete child classes must implement.

An abstract base class defines a contract. It describes behaviour that
child classes are expected to provide.

In this project, every concrete Wi-Fi device must implement `connect()`.
A router and an adapter connect in different ways, so the parent class
should require the method without providing one universal
implementation.

------------------------------------------------------------------------

## 4. The parent class: `WifiDevice`

``` python
class WifiDevice(ABC):
    device_count = 0
```

### `class WifiDevice(ABC):`

-   `class` tells Python that a class is being defined.
-   `WifiDevice` is the class name.
-   `(ABC)` means `WifiDevice` inherits from Python's `ABC` class.
-   Because it inherits from `ABC` and declares an abstract method
    later, it cannot be instantiated directly.

The class represents the common features of Wi-Fi devices.

### `device_count = 0`

This is a **class attribute**.

A class attribute belongs to the class itself and is shared through the
class hierarchy unless shadowed by an instance or subclass attribute.

The project uses it to count successfully initialized Wi-Fi devices.

It is different from an instance attribute such as `self.ssid`, because
each device has its own SSID while the device counter is shared.

------------------------------------------------------------------------

## 5. Constructor and `self`

``` python
def __init__(self, brand, ssid, signal_strength):
    self.brand = brand
    self.ssid = ssid
    self.signal_strength = signal_strength
    WifiDevice.device_count += 1
```

### What is `__init__()`?

`__init__()` is a special method that Python calls to initialize a newly
created object.

For example:

``` python
router = WifiRouter("TP-Link", "Home_WiFi", 85, "WPA3")
```

Python creates the object and then runs its initialization process. The
child constructor calls the parent constructor, which initializes the
shared device attributes.

Strictly speaking, object allocation happens before `__init__()` is
called. `__init__()` initializes the already-created instance.

### What is `self`?

`self` refers to the current object instance.

When this line runs:

``` python
self.brand = brand
```

Python stores the value of the `brand` parameter on the current object.

For two different objects:

``` python
router1 = WifiRouter("TP-Link", "Home_WiFi", 85, "WPA3")
router2 = WifiRouter("Netgear", "Office_WiFi", 75, "WPA2")
```

each object has its own `brand`, `ssid`, and signal strength.

### Why use `self.signal_strength` instead of `self.__signal_strength`?

This is an important design decision.

``` python
self.signal_strength = signal_strength
```

uses the property setter defined later in the class. That setter
validates the initial signal strength before storing it.

If the constructor assigned directly to:

``` python
self.__signal_strength = signal_strength
```

it would bypass the setter and its validation. Invalid initial values
could enter the object.

### Why increment the count after assigning the signal strength?

``` python
WifiDevice.device_count += 1
```

This line executes only after the signal-strength property assignment
succeeds.

If the setter raises a `ValueError`, execution leaves the constructor
before reaching the counter increment. Therefore, an object with invalid
initial signal strength is not counted as successfully initialized.

This is a useful example of keeping object state consistent.

------------------------------------------------------------------------

## 6. Encapsulation: protecting object data

The project stores signal strength in a name-mangled attribute:

``` python
self.__signal_strength
```

The double underscore triggers Python's **name mangling**. For a class
named `WifiDevice`, Python internally changes the attribute name to a
form similar to `_WifiDevice__signal_strength`.

This helps prevent accidental name collisions and discourages direct
external access.

It is important to understand the distinction:

-   `signal_strength`: public attribute/property interface.
-   `_signal_strength`: conventionally internal; still directly
    accessible.
-   `__signal_strength`: name-mangled; not truly inaccessible or
    strictly private.

Python generally relies on conventions and controlled interfaces rather
than enforcing absolute privacy.

### Why encapsulation matters

Suppose a device has a signal strength of 75. If any part of the program
could freely replace it with `-20`, the object could hold invalid data.

Encapsulation provides a controlled route for reading and changing that
value. The setter can reject invalid updates before the internal state
changes.

------------------------------------------------------------------------

## 7. Properties: getter and setter

``` python
@property
def signal_strength(self):
    return self.__signal_strength
```

### The getter

`@property` allows a method to be accessed using attribute syntax.

Instead of writing:

``` python
router.signal_strength()
```

the program can write:

``` python
router.signal_strength
```

The getter returns the internally stored value.

### The setter

``` python
@signal_strength.setter
def signal_strength(self, new_signal):
    if isinstance(new_signal, bool):
        raise ValueError("Signal strength must be a number between 0 and 100")

    if not isinstance(new_signal, (int, float)):
        raise ValueError("Signal strength must be a number between 0 and 100")

    if 0 <= new_signal <= 100:
        self.__signal_strength = new_signal
    else:
        raise ValueError("Signal strength must be a number between 0 and 100")
```

The setter runs whenever code assigns a new value through the property:

``` python
router.signal_strength = 65
```

The setter applies three validation checks.

#### Check 1: Reject Boolean values

``` python
if isinstance(new_signal, bool):
```

In Python, `bool` is a subclass of `int`. As a result:

``` python
isinstance(True, int)  # True
```

Without a separate Boolean check, `True` could be accepted as the
numeric value `1`, and `False` as `0`.

A signal-strength percentage should not accept Boolean input, so the
code rejects it first.

#### Check 2: Accept only numeric input

``` python
if not isinstance(new_signal, (int, float)):
```

The value must be an integer or a floating-point number.

Examples:

-   `85`: accepted type
-   `85.5`: accepted type
-   `"85"`: rejected because it is a string
-   `None`: rejected

The project uses `ValueError` for both invalid types and out-of-range
values. In a larger API, a developer might choose `TypeError` for an
incorrect type and `ValueError` for a valid type with an invalid value.
This project deliberately uses one validation exception for these
invalid inputs.

#### Check 3: Validate the allowed range

``` python
if 0 <= new_signal <= 100:
```

This is a chained comparison. It means:

``` python
0 <= new_signal and new_signal <= 100
```

The boundaries are inclusive.

     Input Expected result   Reason
  -------- ----------------- -----------------------------------
       `0` Accept            Minimum allowed boundary
       `1` Accept            Inside the range
      `85` Accept            Inside the range
     `100` Accept            Maximum allowed boundary
      `-1` Reject            Below minimum
     `101` Reject            Above maximum
    `"85"` Reject            Wrong data type
    `True` Reject            Boolean is not valid signal input

If validation succeeds, the value is stored:

``` python
self.__signal_strength = new_signal
```

If validation fails, `ValueError` is raised and the internal value is
not overwritten.

### Why the previous value remains unchanged

Suppose the router currently has a signal strength of 65:

``` python
router.signal_strength = 65
```

The next assignment is invalid:

``` python
router.signal_strength = 150
```

The setter raises an exception before reaching the storage line. The
original value remains 65.

This protects the object's state from invalid updates.

------------------------------------------------------------------------

## 8. A shared device-information method

``` python
def get_device_info(self):
    return (
        f"Brand: {self.brand}, "
        f"SSID: {self.ssid}, "
        f"Signal Strength: {self.signal_strength}%"
    )
```

This is a normal instance method.

It returns a formatted string containing attributes common to all Wi-Fi
devices.

### Why is this method not abstract?

Both routers and adapters need to display their common information. The
parent class already knows how to format the brand, SSID, and signal
strength.

Making this method abstract would force every child class to repeat the
same implementation.

A method should be abstract when child classes are required to provide
their own implementation. Shared behaviour belongs naturally in the
parent class.

### Why use `return` rather than `print`?

`return` sends the result back to the caller:

``` python
info = router.get_device_info()
print(info)
```

Returning a value makes the method reusable. The caller can print it,
store it, compare it in a test assertion, or include it in a report.

------------------------------------------------------------------------

## 9. Abstraction: the abstract `connect()` method

``` python
@abstractmethod
def connect(self):
    pass
```

This declares `connect()` as an abstract method.

-   `@abstractmethod` marks the method as part of the required
    interface.
-   `pass` is a placeholder. It means the method body does nothing.
-   Concrete child classes must implement this method before their
    objects can be created.

The parent class defines **what** every concrete device must support.
The child classes define **how** their connection behaviour works.

### What happens if we instantiate the parent?

``` python
device = WifiDevice("Test", "Test_WiFi", 80)
```

Python raises a `TypeError` because `WifiDevice` still has an abstract
method that has not been implemented.

This is intentional. The class represents a general device concept,
while the router and adapter classes represent concrete device types.

------------------------------------------------------------------------

## 10. Inheritance: the `WifiRouter` child class

``` python
class WifiRouter(WifiDevice):
    def __init__(self, brand, ssid, signal_strength, security):
        super().__init__(brand, ssid, signal_strength)
        self.security = security
```

### Inheritance

`class WifiRouter(WifiDevice):` means `WifiRouter` inherits from
`WifiDevice`.

The router receives the common functionality of the parent, including:

-   `brand`
-   `ssid`
-   `signal_strength`
-   `get_device_info()`
-   The property getter and setter

The router adds its own `security` attribute.

### Why use `super()`?

``` python
super().__init__(brand, ssid, signal_strength)
```

`super()` provides access to the next implementation in the method
resolution order (MRO). In this single-inheritance example, it invokes
the parent class's constructor.

This avoids repeating the common initialization code in every child
class.

It also ensures that the parent's signal-strength validation and
device-count logic are applied to router objects.

### Router-specific connection method

``` python
def connect(self):
    return (
        f"Router connected securely to {self.ssid} "
        f"using {self.security}"
    )
```

This implements the abstract `connect()` method.

The router uses both its SSID and its security setting to construct a
router-specific result.

------------------------------------------------------------------------

## 11. Inheritance: the `WifiAdapter` child class

``` python
class WifiAdapter(WifiDevice):
    def __init__(self, brand, ssid, signal_strength):
        super().__init__(brand, ssid, signal_strength)

    def connect(self):
        return f"Wi-Fi Adapter connected to {self.ssid}"
```

`WifiAdapter` also inherits from `WifiDevice`.

Its constructor does not need to define a new adapter-specific attribute
in this version of the project, so it delegates common initialization to
the parent.

It implements its own `connect()` method. The adapter does not have the
router's `security` attribute, so its connection message is different.

### Why must both child classes implement `connect()`?

The parent class declares `connect()` as abstract. Every concrete child
class must provide an implementation.

If a child class does not implement the abstract method, that child
remains abstract and cannot be instantiated.

------------------------------------------------------------------------

## 12. Method overriding

Method overriding occurs when a child class provides its own
implementation of a method already defined in a parent class.

Both child classes implement a method named `connect()`:

-   `WifiRouter.connect()` returns a router-specific connection message.
-   `WifiAdapter.connect()` returns an adapter-specific connection
    message.

The method names are the same, but their implementations differ.

This is useful when different device types support the same operation
but need different execution logic.

------------------------------------------------------------------------

## 13. Creating objects

``` python
router = WifiRouter("TP-Link", "Home_WiFi", 85, "WPA3")
adapter = WifiAdapter("Netgear", "Office_WiFi", 75)
```

These statements create two objects.

### Router object

  Parameter           Value
  ------------------- -----------
  `brand`             TP-Link
  `ssid`              Home_WiFi
  `signal_strength`   85
  `security`          WPA3

### Adapter object

  Parameter           Value
  ------------------- -------------
  `brand`             Netgear
  `ssid`              Office_WiFi
  `signal_strength`   75

The router and adapter share common attributes through the parent class,
but each object stores its own values.

The constructors also invoke the signal-strength setter. Both values are
valid, so both objects initialize successfully and the class-level
device counter increases to 2.

------------------------------------------------------------------------

## 14. Displaying device information

``` python
print("=== Router Information ===")
print(router.get_device_info())

print("\n=== Adapter Information ===")
print(adapter.get_device_info())
```

The program calls the inherited `get_device_info()` method on both
objects.

The method uses each object's own attributes, so the router and adapter
produce different information even though they share the same
implementation.

The `\n` character inserts a new line before the adapter heading.

------------------------------------------------------------------------

## 15. Calling the connection methods individually

``` python
print(router.connect())
print(adapter.connect())
```

These are direct method calls.

Python looks at the actual object and runs the corresponding method:

-   `router.connect()` executes `WifiRouter.connect()`.
-   `adapter.connect()` executes `WifiAdapter.connect()`.

Keeping these calls in the project makes it easy to see the behaviour of
each child class separately.

------------------------------------------------------------------------

## 16. Class attribute: tracking the device count

``` python
print("Total Devices:", WifiDevice.device_count)
```

The program reads the class attribute through the parent class.

The counter is incremented in the parent constructor after successful
signal-strength initialization.

For this implementation:

1.  Router initializes successfully: count becomes 1.
2.  Adapter initializes successfully: count becomes 2.
3.  A valid D-Link adapter initializes: count becomes 3.
4.  A later invalid device fails during initialization: count remains 3.

This counter is a simple demonstration of class-level state. In a
production multi-threaded device-management system, shared counters may
need synchronization and more robust lifecycle management.

------------------------------------------------------------------------

## 17. Polymorphism: one interface, different behaviour

``` python
devices = [router, adapter]

for device in devices:
    print(device.connect())
```

This is the project's polymorphism demonstration.

The list contains objects of different child classes. The loop calls the
same method name, `connect()`, on each object.

Python determines which implementation to run based on the actual
object's type:

-   For the router object, it calls `WifiRouter.connect()`.
-   For the adapter object, it calls `WifiAdapter.connect()`.

This is runtime method dispatch.

### Why is this useful in automation?

Imagine an automation framework that tests multiple device types. Each
device object could implement a common operation such as:

-   `connect()`
-   `disconnect()`
-   `reboot()`
-   `run_connectivity_test()`

A shared test runner could call the same method on each object without
needing a long chain of `if/elif` statements for every device type.

This makes the framework easier to extend when a new device class is
introduced.

------------------------------------------------------------------------

## 18. Testing valid and invalid signal-strength updates

The project first performs a valid update:

``` python
router.signal_strength = 65
print("Updated Router Signal:", router.signal_strength)
```

The setter accepts 65 and updates the internal value.

Next, it attempts an invalid update:

``` python
try:
    router.signal_strength = 150
except ValueError as error:
    print("Validation Error:", error)
```

The setter raises `ValueError` because 150 is outside the allowed range.

The `except` block catches that specific exception and prints the error
message.

The program then reads the value again:

``` python
print("Router Signal After Invalid Update:", router.signal_strength)
```

The value remains 65 because the setter rejected 150 before changing the
stored value.

The adapter is also tested with `-10`, which is below the permitted
range. Its previous value remains 75.

### QA interpretation

This is a negative test:

-   **Precondition:** The device already has a valid signal-strength
    value.
-   **Action:** Attempt to assign an invalid value.
-   **Expected result:** Validation rejects the input.
-   **Expected state:** The original signal-strength value remains
    unchanged.

A robust test checks both the exception and the state after the
exception.

------------------------------------------------------------------------

## 19. Testing device-count behaviour

``` python
new_adapter = WifiAdapter("D-Link", "Guest_WiFi", 90)
```

This is a valid object creation. The device count increases from 2 to 3.

The next creation uses an invalid signal strength:

``` python
try:
    invalid_adapter = WifiAdapter("ASUS", "Invalid_WiFi", 150)
except ValueError as error:
    print("Device Creation Error:", error)
```

The parent constructor attempts to assign the signal strength through
the property. The setter rejects 150 and raises `ValueError`.

Because initialization stops before the counter increment, the device
count remains 3.

Updating an existing device's signal strength does not create another
object, so it does not increment the device count.

### Important distinction

-   Creating a valid object increments the counter.
-   Updating an existing object's property does not increment the
    counter.
-   Failed initialization does not reach the increment statement.

------------------------------------------------------------------------

## 20. Boundary-value testing

The project checks the minimum and maximum permitted values:

``` python
minimum_device = WifiAdapter("Test", "Min_WiFi", 0)
maximum_device = WifiAdapter("Test", "Max_WiFi", 100)
```

Both should be accepted because the validation condition is inclusive:

``` python
0 <= new_signal <= 100
```

It then checks values immediately outside the range:

``` python
WifiAdapter("Test", "Invalid_WiFi", -1)
WifiAdapter("Test", "Invalid_WiFi", 101)
```

Both should raise `ValueError`.

### Boundary-value test matrix

  Test case     Input Expected result
  ----------- ------- -----------------
  TC06              0 Accept
  TC07            100 Accept
  TC08             -1 Reject
  TC09            101 Reject

Boundary-value analysis focuses on values at, just below, and just above
the limits of an accepted range.

This technique is widely used in software testing because defects often
occur around boundaries.

------------------------------------------------------------------------

## 21. Data-type validation tests

``` python
WifiAdapter("Test", "String_WiFi", "85")
WifiAdapter("Test", "Boolean_WiFi", True)
```

These tests check that the setter validates the type as well as the
numerical range.

-   `"85"` is a string, not an integer or float.
-   `True` is a Boolean. Although Python treats Boolean as a subclass of
    integer, this project explicitly rejects it.

Both attempts should raise `ValueError`.

### QA interpretation

A range check alone is not enough. Input validation should check:

1.  Whether the value has an acceptable type.
2.  Whether the value is within the permitted range.
3.  Whether invalid input leaves the object in a consistent state.

------------------------------------------------------------------------

## 22. Testing abstraction

``` python
try:
    device = WifiDevice("Test", "Test_WiFi", 80)
except TypeError as error:
    print("TC12: PASS - Abstract class cannot be instantiated")
    print("Reason:", error)
```

The test attempts to create an object from the abstract parent class.

Python raises `TypeError` because the abstract `connect()` method has
not been implemented in `WifiDevice`.

The exception is expected, so the test reports PASS.

This is a negative test of the class design contract.

------------------------------------------------------------------------

## 23. Final device-count calculation

The five successfully created devices are:

  Creation                    Resulting count
  ------------------------- -----------------
  Initial router                            1
  Initial adapter                           2
  Valid D-Link adapter                      3
  Minimum-boundary device                   4
  Maximum-boundary device                   5

The following attempts do not increase the count:

-   Invalid ASUS adapter with signal strength 150
-   Adapter with signal strength -1
-   Adapter with signal strength 101
-   Adapter with string signal strength `"85"`
-   Adapter with Boolean signal strength `True`
-   Direct attempt to instantiate abstract `WifiDevice`

Therefore, the final successful device count is **5**.

------------------------------------------------------------------------

## 24. Python execution flow: from start to finish

When `python main.py` runs, Python processes the program in this general
order:

1.  Imports `ABC` and `abstractmethod`.
2.  Defines the `WifiDevice` class, including its constructor, methods,
    property, setter, and abstract method.
3.  Defines the `WifiRouter` child class.
4.  Defines the `WifiAdapter` child class.
5.  Creates the router object.
    -   The router constructor calls `super().__init__()`.
    -   The parent initializes common attributes.
    -   The property setter validates the initial signal strength.
    -   The device counter increments after successful validation.
6.  Creates the adapter object through the same parent initialization
    path.
7.  Prints router and adapter information.
8.  Calls each connection method individually.
9.  Prints the current device count.
10. Runs the polymorphism loop.
11. Tests valid and invalid signal-strength updates.
12. Tests whether valid and invalid object creation affects the device
    count correctly.
13. Tests the lower and upper boundaries.
14. Tests invalid data types.
15. Tests that the abstract parent cannot be instantiated.
16. Prints the final successful device count.

The order matters. For example, the counter increment happens only after
the setter succeeds. This is why invalid constructor input does not
increase the count.

------------------------------------------------------------------------

## 25. Test coverage summary

  -----------------------------------------------------------------------
  Test area                           What is verified
  ----------------------------------- -----------------------------------
  Object creation                     Router and adapter objects
                                      initialize with valid data.

  Shared attributes                   Both device types expose common
                                      device information.

  Child-specific behaviour            Router and adapter return different
                                      connection messages.

  Inheritance                         Child classes reuse parent
                                      functionality.

  Polymorphism                        One loop invokes the correct child
                                      method.

  Signal update                       A valid signal value is accepted.

  Invalid update                      Out-of-range values are rejected.

  State preservation                  Failed updates do not overwrite the
                                      previous value.

  Device count                        Only successfully initialized
                                      objects are counted.

  Lower boundary                      0 is accepted.

  Upper boundary                      100 is accepted.

  Below minimum                       -1 is rejected.

  Above maximum                       101 is rejected.

  Invalid type                        String and Boolean inputs are
                                      rejected.

  Abstraction                         The abstract parent class cannot be
                                      instantiated.
  -----------------------------------------------------------------------

### What this project does not yet test

This is an OOP learning and validation project. It does not currently:

-   Connect to a physical router or adapter.
-   Read live RSSI or Wi-Fi telemetry from an operating system.
-   Change wireless configuration.
-   Execute actual network connectivity tests.
-   Use `pytest` or another automated test framework.
-   Persist device information to a database or API.

These are possible future extensions, but they are not claimed as
implemented features.

------------------------------------------------------------------------

## 26. Code-design observations and possible improvements

The implementation is suitable for demonstrating the targeted OOP
concepts. A production system could extend it in several ways:

1.  **Use more specific exception types:** `TypeError` for invalid data
    types and `ValueError` for out-of-range numeric values.
2.  **Validate other attributes:** For example, check that brand, SSID,
    and security are non-empty strings.
3.  **Add automated unit tests:** Use `pytest` to test getters, setters,
    constructors, abstract-class restrictions, and connection behaviour.
4.  **Separate implementation and tests:** Move the classes into a
    module such as `wifi_devices.py` and place tests in a separate
    `tests/` directory.
5.  **Improve device-count lifecycle management:** A class-level counter
    is useful for this demonstration, but a real system may need
    explicit registration, removal, and concurrency handling.
6.  **Use logging:** Replace diagnostic `print()` statements with
    Python's `logging` module in a larger application.

These are improvement opportunities, not defects that invalidate the
current learning project.

------------------------------------------------------------------------

## 27. Common mistakes encountered and their lessons

  -------------------------------------------------------------------------
  Mistake                 Why it matters          Correct approach
  ----------------------- ----------------------- -------------------------
  Using `==` instead of   `==` compares values;   Use `=` to update an
  `=` in an assignment    it does not assign one. attribute.

  Referring to an         The variable is not     Add it as a constructor
  undefined `security`    available unless passed parameter for the router.
  variable                or defined.             

  Using `brand` where the Both are strings, so    Use the correct
  SSID was required       the code may run but    attribute, `self.ssid`.
                          show the wrong          
                          information.            

  Assuming `_name` is     A single underscore is  Treat it as internal by
  private                 a convention, not       convention.
                          access enforcement.     

  Assuming `__name` is    Double underscore       Use the property as the
  absolutely private      triggers name mangling, supported interface.
                          not strict privacy.     

  Assigning directly to   This bypasses setter    Assign through
  the private signal      validation.             `self.signal_strength`.
  field in the                                    
  constructor                                     

  Forgetting the abstract A child class remains   Implement `connect()` in
  method implementation   abstract if it does not every concrete child
                          implement the required  class.
                          method.                 

  Assuming 100 is invalid The range condition     Test 0 and 100 as valid
                          includes both           boundaries.
                          endpoints.              

  Treating `True` as a    `bool` is a subclass of Reject Boolean values
  valid signal value      `int` in Python.        before the numeric type
                                                  check.

  Incrementing a counter  Failed initialization   Increment only after
  before validation       could be counted as     required initialization
                          successful.             succeeds.
  -------------------------------------------------------------------------

------------------------------------------------------------------------

## 28. Interview questions and model answers

### Q1. Why use `@abstractmethod` on `connect()` instead of defining a normal method in the parent?

**Model answer:**

An abstract method enforces a contract. It ensures that every concrete
child class provides its own `connect()` implementation before an object
can be created. If it were a normal parent method, a child could inherit
it without implementing device-specific connection behaviour.

### Q2. Why is `get_device_info()` a normal method instead of an abstract method?

**Model answer:**

All device types share the same basic information: brand, SSID, and
signal strength. The parent class already knows how to format those
attributes, so a normal method avoids duplicate code. An abstract method
is appropriate when each child must provide its own implementation.

### Q3. Why use `self.signal_strength = signal_strength` in the constructor instead of assigning directly to `self.__signal_strength`?

**Model answer:**

Assigning through the property invokes the setter. This validates the
initial value when the object is created, as well as later updates.
Direct assignment to the private attribute would bypass that validation.

### Q4. What does `super().__init__()` do?

**Model answer:**

`super()` provides access to the next class implementation in the method
resolution order. In this project, it calls the parent constructor so
that common attributes are initialized and the parent's validation and
device-count logic are reused.

### Q5. Why use a loop with `device.connect()` for different device objects?

**Model answer:**

This demonstrates polymorphism. The same method call invokes the correct
overridden implementation based on the actual object type. A shared test
runner can work with different device types without hardcoding a
separate conditional branch for each one.

### Q6. What does a failed signal-strength update demonstrate?

**Model answer:**

It demonstrates encapsulation and controlled state changes. The setter
validates the new value and raises an exception if it is invalid. Since
the internal assignment is not reached, the previous valid value remains
unchanged.

### Q7. Why is `device_count` incremented after signal validation?

**Model answer:**

The counter should represent successfully initialized devices. If signal
validation fails during construction, the exception interrupts the
constructor before the counter increment. This prevents invalid
initialization attempts from being counted as successful devices.

### Q8. Why are 0 and 100 accepted, while -1 and 101 are rejected?

**Model answer:**

The condition `0 <= new_signal <= 100` includes both endpoints.
Boundary-value analysis verifies the minimum and maximum allowed values,
along with values immediately outside the range.

### Q9. Why explicitly reject Boolean values when Python considers `bool` a subclass of `int`?

**Model answer:**

Because `isinstance(True, int)` evaluates to `True`, a normal integer
check would accept `True` as 1 and `False` as 0. Signal strength should
be numeric measurement data, not a Boolean flag, so the code checks for
Boolean values first.

### Q10. Why can't the abstract parent class be instantiated?

**Model answer:**

The parent class contains an abstract `connect()` method that has not
been implemented there. Python prevents creating an instance of a class
with unimplemented abstract methods. Concrete child classes must
implement the required method.

### Q11. What is the difference between a class attribute and an instance attribute in this project?

**Model answer:**

`device_count` is a class attribute shared at class level. Attributes
such as `brand`, `ssid`, and `security` belong to individual objects.
Each device can have different instance-attribute values, while the
class counter tracks the shared total.

### Q12. What is the difference between method overriding and polymorphism?

**Model answer:**

Method overriding is the act of providing a child-class implementation
of a method defined in the parent. Polymorphism is the broader behaviour
that allows the same interface or method call to produce different
results depending on the actual object. The two `connect()`
implementations demonstrate overriding, while the common loop
demonstrates polymorphism.

------------------------------------------------------------------------

## 29. Final project summary

The Wi-Fi Device Management System demonstrates how Python OOP can model
related device types while keeping shared functionality in a parent
class and device-specific behaviour in child classes.

The project uses:

-   **Abstraction** to require a connection method.
-   **Inheritance** to reuse common device functionality.
-   **Encapsulation** to protect signal-strength state.
-   **Properties** to validate values through a controlled interface.
-   **Polymorphism** to call different connection implementations
    through one common method.
-   **Exception handling** to manage invalid input.
-   **Boundary-value testing** to verify the permitted signal-strength
    range.

The final observed run successfully created **5 devices**. Invalid
signal values and invalid data types were rejected, failed updates
preserved previous values, and the abstract parent class could not be
instantiated.

This project is a foundation for the next stage of the learning journey:
writing automated tests for these behaviours with `pytest`.

------------------------------------------------------------------------

## 30. Learning resource

The following Hindi-language tutorial was selected as a revision
resource for the OOP topics covered in this project. It is included as a
reference; inclusion here does not imply that it has been watched or
completed.

**OOPS Complete Tutorial in 1 Shot \| AI ML Python Full Course**\
By Priyanshi Rathore

https://www.youtube.com/watch?v=FrBLS0ahYQA

# Wi-Fi Test Execution Report Generator

## Project Overview

The **Wi-Fi Test Execution Report Generator** is a Python-based QA automation project designed to read Wi-Fi test execution results, validate test statuses, calculate execution statistics, and generate structured test reports in JSON and CSV formats.

The project simulates a practical QA reporting workflow where test execution results are collected, validated, processed, and converted into reports for analysis and documentation.

It demonstrates how Python can be used to automate repetitive QA reporting activities and improve test result management.

## Project Objectives

- Read Wi-Fi test execution results from a text file.
- Validate test execution statuses.
- Identify malformed and invalid test records.
- Calculate test execution statistics.
- Calculate the overall test pass percentage.
- Generate structured JSON and CSV reports.
- Handle missing input files using exception handling.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Programming and automation |
| JSON | Structured test report generation |
| CSV | Tabular test report generation |
| File Handling | Reading input and writing reports |
| Exception Handling | Managing missing input files and execution errors |

## Project Structure

```text
day2_wifi_test_report/
│
├── main.py
├── test_functions.py
├── wifi_test_results.txt
├── wifi_test_report.json
└── wifi_test_report.csv
```

## Project Workflow

1. **Input Collection:** Read Wi-Fi test execution records from `wifi_test_results.txt`.
2. **Data Processing:** Split records into individual fields and clean the input using string methods.
3. **Status Validation:** Validate test statuses using a reusable function.
4. **Record Classification:** Identify PASS, FAIL, NOT EXECUTED, INVALID, and MALFORMED records.
5. **Statistics Calculation:** Calculate test execution counts and pass percentage.
6. **Report Generation:** Generate JSON and CSV reports containing the processed test results and execution summary.

## Key Features

### 1. Test Status Validation

Implemented a reusable function named `validate_test_status()` to validate execution statuses.

Supported statuses:

- PASS
- FAIL
- NOT EXECUTED

Any unrecognized status is classified as INVALID.

### 2. Test Execution Statistics

Implemented `calculate_pass_percentage()` to calculate the test pass percentage.

Formula:

```text
Pass Percentage =
(Passed Test Cases / Valid Test Cases) * 100
```

The function also handles zero test cases safely by returning 0 instead of causing a division-by-zero error.

### 3. Malformed Record Detection

The program checks whether each input record contains the expected three fields:

- Test ID
- Test Name
- Status

Records that do not meet this structure are classified as MALFORMED.

### 4. JSON Report Generation

Generates `wifi_test_report.json` containing the test execution summary.

The report includes:

- Total test cases
- Valid test cases
- Passed test cases
- Failed test cases
- Not executed test cases
- Invalid test cases
- Malformed records
- Pass percentage

### 5. CSV Report Generation

Generates `wifi_test_report.csv` with individual test execution records.

CSV columns:

| Column | Description |
|---|---|
| Test ID | Unique test case identifier |
| Test Name | Name of the executed test |
| Status | Test execution status |
| Validation | Validation result |

### 6. Exception Handling

Implemented exception handling using `try` and `except` to handle missing input files.

If `wifi_test_results.txt` is unavailable, the program displays:

```text
Test results file not found
```

The program avoids proceeding with report calculations when the input file cannot be found.

## Sample Input

**File:** `wifi_test_results.txt`

```text
TC001,Connection Test,PASS
TC002,Security Test,PASS
TC003,Signal Strength Test,FAIL
TC004,Throughput Test,PASS
TC005,Roaming Test,NOT EXECUTED
TC006,Stability Test,FAIL
```

## Sample Execution Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 6 |
| Passed | 3 |
| Failed | 2 |
| Not Executed | 1 |
| Invalid | 0 |
| Malformed | 0 |
| Pass Percentage | 50.00% |

*Pass percentage is calculated using executed valid PASS and FAIL test cases.*

## Python Concepts Demonstrated

This project applies the following Python programming concepts:

- Functions and return values
- Modules and imports
- File handling using `open()` and context managers (`with`)
- File reading using `readlines()`
- String manipulation using `split()` and `strip()`
- Conditional statements and loops
- Variables and counters
- Exception handling (`try`, `except`, `else`, `finally`)
- Raising exceptions using `raise`
- JSON serialization and deserialization
- CSV reading and writing
- Data validation
- Reusable code and modular programming

## How to Run the Project

### Prerequisites

- Python 3 installed on your system.
- Git installed (optional, for repository management).

### Step 1: Clone the Repository

```bash
git clone https://github.com/JyotiSamant/wlan-automation-python.git
```

### Step 2: Navigate to the Project Directory

```bash
cd wlan-automation-python/day2_wifi_test_report
```

### Step 3: Execute the Program

```bash
python main.py
```

### Step 4: View Generated Reports

After successful execution, check the following files:

- `wifi_test_report.json`
- `wifi_test_report.csv`

These contain the generated test execution results and summary.

## Learning Outcomes

Through this project, I gained practical experience in:

- Building modular Python programs.
- Processing real test execution data.
- Implementing reusable data validation functions.
- Automating QA test reporting.
- Handling file-related exceptions.
- Generating structured JSON and CSV reports.
- Applying Python programming concepts to a practical Wi-Fi QA use case.

## Future Enhancements

- Integrate automated test execution data from actual WLAN test scripts.
- Add timestamp-based test execution tracking.
- Generate HTML-based test reports.
- Integrate automated defect tracking.
- Extend reporting with test execution trends and historical analysis.



*This project was developed as part of my hands-on QA and Python Automation learning journey, applying programming concepts to practical Wi-Fi test reporting scenarios.*

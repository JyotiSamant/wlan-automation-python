import json
import csv
from test_functions import validate_test_status, calculate_pass_percentage
records= []
should_continue = True
try:

    with open("wifi_test_results.txt", "r") as file:
        records = file.readlines()

except FileNotFoundError:
    print("Test results file not found")
    should_continue = False

if should_continue:

    pass_count = 0
    fail_count = 0
    not_executed_count = 0
    invalid_count = 0
    malformed_count = 0

    test_report_rows = []

    print("===== WIFI TEST EXECUTION REPORT =====")

    for record in records:
        parts = record.split(",")

        if len(parts) != 3:
            malformed_count += 1
            print(f"Malformed test record: {record.strip()}")

            test_report_rows.append({
            "Test ID": "",
            "Test Name": "",
            "Status": "",
            "Validation": "MALFORMED"
            })
            continue

        test_id = parts[0].strip()
        test_name = parts[1].strip()
        status = parts[2].strip()            

        validated_status = validate_test_status(status)

        test_report_rows.append({
            "Test ID": test_id,
            "Test Name": test_name,
            "Status": status,
            "Validation": validated_status
        })


        print(f"Test ID {test_id} | Test Name {test_name} | Status {status}")


        if  validated_status == "PASS":
            pass_count += 1
        elif  validated_status == "FAIL":
            fail_count += 1
        elif validated_status == "NOT EXECUTED":
            not_executed_count += 1
        else:
            invalid_count += 1

    valid_test_count = pass_count + fail_count + not_executed_count
    pass_percentage = calculate_pass_percentage(pass_count, valid_test_count)

    print("===== CSV REPORT DATA =====")
    print(test_report_rows)
    fieldnames = ["Test ID", "Test Name", "Status", "Validation"]

    with open("wifi_test_report.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(test_report_rows)



    print("===== EXECUTION SUMMARY =====")
    print(f"Total Test case: {len(records)}")
    print(f"Valid Test Cases: {valid_test_count}")
    print(f"Pass: {pass_count}")
    print(f"Fail: {fail_count}")
    print(f"Not Executed: {not_executed_count}")
    print(f"Invalid: {invalid_count}")
    print(f"Pass Percentage: {pass_percentage}%")



    test_report ={
        "total_test_cases": valid_test_count + invalid_count,
        "valid_test_cases": valid_test_count,
        "passed": pass_count,
        "failed": fail_count,
        "not_executed": not_executed_count,
        "invalid": invalid_count,
        "malformed": malformed_count,
        "pass_percentage": pass_percentage
    }


    print(test_report)

    with open("wifi_test_report.json", "w") as file:
        json.dump(test_report, file, indent= 4)
    print("JSON report generated successfully")
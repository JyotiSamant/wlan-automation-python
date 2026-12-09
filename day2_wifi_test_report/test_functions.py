def validate_test_status(status):
    if status == "PASS":
        return "PASS"
    elif status == "FAIL":
        return "FAIL"
    elif status == "NOT EXECUTED":
        return "NOT EXECUTED"
    else:
        return "INVALID"
    
    
def calculate_pass_percentage(pass_count, total_count):

    if total_count == 0:
        return 0

    pass_percentage = (pass_count / total_count) * 100

    return round(pass_percentage, 2)


'''print(validate_test_status("PASS"))
print(validate_test_status("FAIL"))
print(validate_test_status("INVALID STATUS"))
print(calculate_pass_percentage(3, 6))
print(calculate_pass_percentage(0, 0))
'''
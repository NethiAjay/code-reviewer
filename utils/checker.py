def check_issues(code):
    issues = []
    lines = code.split("\n")

    # Count functions
    function_lines = []
    inside_function = False
    count = 0

    for line in lines:
        if line.strip().startswith("def "):
            inside_function = True
            count = 1
        elif inside_function:
            if line.startswith(" ") or line.startswith("\t"):
                count += 1
            else:
                function_lines.append(count)
                inside_function = False

    # Check long functions
    for f in function_lines:
        if f > 50:
            issues.append("A function is too long (>50 lines)")

    # Too many variables
    if code.count("=") > 15:
        issues.append("Too many variables used")

    # Bad naming
    if "temp" in code or "var" in code:
        issues.append("Use meaningful variable names instead of 'temp' or 'var'")

    # Missing comments
    if "#" not in code:
        issues.append("No comments found in code")

    return issues
def check_good_practices(code):
    good = []

    if "#" in code:
        good.append("Good use of comments")

    if "def " in code:
        good.append("Functions are used properly")

    if len(code.split("\n")) < 50:
        good.append("Code is concise and readable")

    return good
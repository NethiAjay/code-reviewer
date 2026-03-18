def analyze_code(code):
    lines = code.split("\n")
    
    analysis = {
        "total_lines": len(lines),
        "long_lines": [],
        "function_count": 0
    }

    for line in lines:
        if len(line) > 80:
            analysis["long_lines"].append(line)

        if "def " in line:
            analysis["function_count"] += 1

    return analysis
def calculate_quality_score(issues):
    score = 100

    for issue in issues:
        if "long" in issue:
            score -= 20
        elif "variables" in issue:
            score -= 15
        elif "comments" in issue:
            score -= 10
        else:
            score -= 5

    return max(score, 0)
def generate_suggestions(issues):
    suggestions = []

    for issue in issues:
        if "too long" in issue:
            suggestions.append("Break the function into smaller reusable functions")
        
        if "variables" in issue:
            suggestions.append("Reduce unnecessary variables and reuse existing ones")

        if "meaningful" in issue:
            suggestions.append("Use descriptive variable names for better readability")

        if "comments" in issue:
            suggestions.append("Add comments to explain logic")

    return suggestions


def generate_questions(code):
    questions = []

    if "for" in code or "while" in code:
        questions.append("What is the time complexity of this loop?")

    if "def" in code:
        questions.append("Can you optimize this function further?")

    if "=" in code:
        questions.append("How is memory managed in this code?")

    return questions
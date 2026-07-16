import re

def agent_decision(question, pdf_uploaded):

    question = question.lower().strip()

    calculator_keywords = [
        "calculate",
        "sum",
        "average",
        "multiply",
        "divide",
        "percentage"
    ]

    words = question.split()

    
    for word in calculator_keywords:
        if word in words:
            return "calculator"

    
    if re.fullmatch(
        r"[0-9+\-*/(). ]+",
        question
    ):
        return "calculator"

    
    if pdf_uploaded:
        return "retrieval"

    
    return "llm"
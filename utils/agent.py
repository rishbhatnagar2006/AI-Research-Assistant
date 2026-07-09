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

    # Calculator keyword detection
    words=question.split()
    
    for word in calculator_keywords:
        if word in words:
            return "calculator"

    # Mathematical expression detection
    math_symbols = ["+", "-", "*", "/"]

    if any(symbol in question for symbol in math_symbols):
        numbers_present = any(char.isdigit() for char in question)

        if numbers_present:
            return "calculator"

    # If a PDF exists, use retrieval
    if pdf_uploaded:
        return "retrieval"

    # Otherwise use normal LLM
    return "llm"
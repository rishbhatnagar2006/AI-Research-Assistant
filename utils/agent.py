def agent_decision(question):
    question = question.lower()

    retrieval_words = [
        "pdf", "document", "chapter",
        "page", "file", "resume", "notes"
    ]

    for word in retrieval_words:
        if word in question:
            return "retrieval"

    return "llm"
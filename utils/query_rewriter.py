def rewrite_query(query):

    query_lower = query.lower().strip()

    rewrite_map = {
        "summarize it":
            "summarize the uploaded document",

        "summary":
            "provide a summary of the uploaded document",

        "compare them":
            "compare the uploaded documents",

        "compare":
            "compare the uploaded documents",

        "what about projects":
            "what projects are mentioned in the uploaded document",

        "what about skills":
            "what skills are mentioned in the uploaded document",

        "what about education":
            "what education details are mentioned in the uploaded document",

        "skills":
            "what skills are mentioned in the uploaded document",

        "projects":
            "what projects are mentioned in the uploaded document",

        "education":
            "what education details are mentioned in the uploaded document"
    }

    return rewrite_map.get(
        query_lower,
        query
    )
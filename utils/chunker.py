def chunk_text(pages, file_name, chunk_size=1200, overlap=200):
    chunks = []

    for page_data in pages:
        text = page_data["text"]
        page_no = page_data["page"]

        if not text or text.strip() == "":
            continue

        
        if len(text) <= chunk_size:
            chunks.append({
                "chunk": text,
                "page": page_no,
                "document": file_name
            })
            continue

        
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]

            chunks.append({
                "chunk": chunk,
                "page": page_no,
                "document": file_name
            })

            start += chunk_size - overlap

    return chunks
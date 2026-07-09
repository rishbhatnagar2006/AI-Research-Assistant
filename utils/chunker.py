from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_text(pages, file_name):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", ".", " ", ""]
    )

    chunks = []

    for page_data in pages:
        text = page_data["text"]
        page_no = page_data["page"]

        if not text or text.strip() == "":
            continue

        split_chunks = text_splitter.split_text(text)

        for chunk in split_chunks:
            chunks.append({
                "chunk": chunk,
                "page": page_no,
                "document": file_name
            })

    return chunks
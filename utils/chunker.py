from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_text(pages, file_name):

    
    parent_splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=300,
        separators=["\n\n", "\n", ".", " ", ""]
    )

    
    child_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", ".", " ", ""]
    )

    chunks = []

    for page_data in pages:

        text = page_data["text"]
        page_no = page_data["page"]

        if not text or text.strip() == "":
            continue

        
        parent_chunks = parent_splitter.split_text(text)

       
        for parent_id, parent_chunk in enumerate(parent_chunks):

            child_chunks = child_splitter.split_text(parent_chunk)

            for child_chunk in child_chunks:

                chunks.append({
                    "chunk": child_chunk,
                    "page": page_no,
                    "document": file_name,

                    
                    "parent_text": parent_chunk,
                    "parent_id": f"{file_name}_{page_no}_{parent_id}"
                })

    return chunks
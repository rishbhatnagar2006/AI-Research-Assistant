from pypdf import PdfReader

def extract_text_from_pdf(uploaded_file):
    pages = []

    pdf_reader = PdfReader(uploaded_file)

    for page_num, page in enumerate(pdf_reader.pages, start=1):
        page_text = page.extract_text()

        if page_text:
            pages.append({
                "page": page_num,
                "text": page_text
            })

    return pages


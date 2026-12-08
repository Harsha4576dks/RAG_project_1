from pypdf import PdfReader

def extract_text(pdf_path):

    reader = PdfReader(pdf_path)
    pages =  []

    for page_number, page in enumerate(reader.pages):

        text = page.extract_text() or ""
        text = text.strip()

        if text:
            pages.append({
                "page_number": page_number + 1,
                "text": text
            })

    return pages

def create_chunks(pages):

    chunks = []
    chunk_size = 500

    for page in pages:

        paragraphs = [
            p.strip()
            for p in page["text"].split("\n\n")
            if p.strip()
        ]

        current_chunk = ""

        for paragraph in  paragraphs:
            if len(paragraph) > paragraphs:
                
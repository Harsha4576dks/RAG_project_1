import os

from pypdf import PdfReader
from dotenv import load_dotenv
from openai import OpenAI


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
            if len(paragraph) > chunk_size:

                if current_chunk:
                    chunks.append({
                        "text": current_chunk,
                        "page_number": page["page_number"]
                    })
                    current_chunk = ""

                for start in range(0, len(paragraph), chunk_size):

                    piece = paragraph[start:start + chunk_size].strip()

                    if piece:
                        chunks.append({
                            "text": piece,
                            "page_number": page["page_number"]
                        })

                continue

            if len(current_chunk) + len(paragraph) <= chunk_size:
                current_chunk = (
                    current_chunk + "\n\n" + paragraph
                    if current_chunk else paragraph
                )

            else:

                chunks.append({
                    "text": current_chunk,
                    "page_number": page["page_number"]
                })

                current_chunk = paragraph

        if current_chunk:
            chunks.append({
                "text": current_chunk,
                "page_number": page["page_number"]
            })

    return chunks

def generate_embeddings(chunks):

    load_dotenv()
   
    openai_client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    batch_size = 50
    all_embeddings = []

    for start in range(0, len(texts), batch_size):

        batch = texts[start:start + batch_size]

        response = openai_client.embeddings.create(
            model = "nvidia/nemotron-3.5-embed-1b:free",
            input = batch
        )

        embeddings = sorted(
            response.data,
            key = lambda item: item.index
        )

        for item in embeddings:
            all_embeddings.append(item.embedding)

    return all_embeddings
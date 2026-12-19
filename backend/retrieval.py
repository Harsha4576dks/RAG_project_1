import os
import sys
import chromadb

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name = "pdf_documents"
)

openai_client  = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)



def generate_query_embedding(question):

    response =  openai_client.embeddings.create(
        model = "nvidia/nemotron-3.5-embed-1b:free",
        input = [question]
    )

    return response.data[0].embedding


def retrieve_documents(question, top_k=3, source=None, max_distance=None):

    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    query_embedding = generate_query_embedding(question)

    search_options = {
        "query_embeddings": [query_embedding],
        "n_results": min(top_k, total_chunks),
        "include": ["documents", "metadatas", "distances"]
    }

    if source:
        search_options["where"] = {
            "source": source
            }

    results = collection.query(**search_options)

    retrieved_chunks = []

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    ids = results["ids"][0]

    for chunk_id, document, metadata, distance in zip(
         ids,
         documents,
         metadatas,
         distances
    ):

        if max_distance is not None and distance > max_distance:
           continue

        retrieved_chunks.append({
    "id": chunk_id,
    "text": document,
    "source": metadata["source"],
    "page_number": metadata["page_number"],
    "distance": distance
})

    return retrieved_chunks


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")

    results = retrieve_documents(
        question="What is a function?",
        top_k=3,
        source="python.pdf"
    )

    if not results:
        if collection.count() == 0:
            print("No documents are indexed. Run ingestion.py first.")
        else:
            print("No relevant documents found for source:", "python.pdf")

    for result in results:
        print("\nSource:", result["source"])
        print("Page:", result["page_number"])
        print("Distance:", result["distance"])
        print("Content:", result["text"])
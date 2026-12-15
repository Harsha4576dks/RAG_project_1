from retrieval import collection

records = collection.get(
    include=["documents", "metadatas"]
)

for chunk_id, document in zip(
    records["ids"]
    records["documents"]
):

    print("\nID:", chunk_id)
    print("Content:", document)
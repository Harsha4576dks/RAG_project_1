from retrieval import collection
from retrieval import retrieve_documents

records = collection.get(
    include=["documents", "metadatas"]
)

for chunk_id, document in zip(
    records["ids"],
    records["documents"]
):
    print("\nID:", chunk_id)
    print("Content:", document)

def calculate_recall(relevant_ids, retrieved_ids):

    if not relevant_ids:
        return 0.0

    relevant_set = set(relevant_ids)
    retrieved_set = set(retrieved_ids)

    correct_chunks = relevant_set.intersection(
        retrieved_set
    )

    recall  = len(correct_chunks) / len(relevant_set)

    return recall

relevant_chunks = ["A", "B", "C", "D"]

retrieved_chunks = ["A", "C", "E"]

score = calculate_recall(
    relevant_chunks,
    retrieved_chunks
)

print("Recall", score)
print("Recall Percentage:", score * 100)


def evaluate_retrieval(test_cases):

    scores= []

    for test in test_cases:
        question = test["question"]
        expected_ids = test["relevant_chunk_ids"]

        results = retrieve_documents(
            question,
            top_k=5,
            max_distance=None
        )

        retrieved_ids = [
            result["id"] for result in results
        ]

        score = calculate_recall(
            expected_ids,
            retrieved_ids
        )

        scores.append(score)

        print("\nQuestion:", question)
        print("Recall:", round(score, 2))

    if scores:
        average_recall = sum(scores) / len(scores)

        print("\n Average Recall:", round(average_recall, 2))

    else:
        print("No evaluation questions available")
import json

from rag_pipeline import answer_question

def load_dataset():

    with open(
        "evaluation/test_dataset.json",
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)

def evaluate_rag():

    dataset = load_dataset()

    total_questions = len(dataset)

    successful_answers = 0

    results = []

    for item in dataset:

        question = item["question"]

        expected_answer = item["expected_answer"]

        print("\nQuestion:", question)

        response = answer_question(question)

        if response["status"] == "success":

            successful_answers += 1

            generated_answer = response["answer"]

        else:

            generated_answer = ""

        results.append({

            "question": question,

            "expected_answer": expected_answer,

            "generated_answer": generated_answer

        })

        print("Expected:", expected_answer)

        print("Generated:", generated_answer)

    success_rate = (
        successful_answers / total_questions
    ) * 100 if total_questions else 0

    print("\n----- EVALUATION REPORT -----")

    print("Total questions:", total_questions)

    print("Successful answers:", successful_answers)

    print("Success rate:", round(success_rate, 2), "%")

    return results


def calculate_keyword_coverage(expected, generated):
    print("Keyword coverage:", score, "%")

    expected_words = set(
        expected.lower().split()
    )

    generated_words = set(
        generated.lower().split()
    )

    if not expected_words:
        return 0

    matching_words = expected_words.intersection(
        generated_words
    )

    score = (
        len(matching_words) / len(expected_words)
    ) * 100

    return round(score, 2)


if __name__ == "__main__":

    evaluate_rag()
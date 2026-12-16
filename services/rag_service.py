from rag_pipeline import answer_question

def process_question(question: str):

    result = answer_question(question)

    if result["status"] != "success":
        raise RuntimeError(result["answer"])

    return result
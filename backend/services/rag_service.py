from rag_pipeline import answer_question
from logger_config import logger

def process_question(question: str):

    logger.info("Processing a RAG question")

    try:

        result = answer_question(question)

        if result["status"] != "success":
            logger.warning("RAG pipeline could not answer")
            raise RuntimeError("Unable to process question")

        logger.info("Question processed successfully")

        return result

    except RuntimeError:
        raise

    except Exception:
        logger.exception("Unexpected error in RAG service")
        raise
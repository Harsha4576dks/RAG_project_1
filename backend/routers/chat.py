from fastapi import APIRouter, HTTPException

from schemas.chat_schema import ( QuestionRequest, AnswerResponse)

from services.rag_service import process_question



router = APIRouter(
    prefix="/chat",
    tags=["RAG Chat"]
)


@router.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):

    try:

        result = process_question(request.question)

        return result

    except RuntimeError:

        raise HTTPException(
            status_code=503,
            detail="The RAG service could not process your question."
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Internal server error."
        )
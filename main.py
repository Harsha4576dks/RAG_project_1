from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException
from rag_pipeline import answer_question


app = FastAPI(
    title="PDF RAG Assistant",
    description="Ask questions about uploaded PDF documents",
    version="1.0.0"
)


class QuestionRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=2000
    )


class SourceResponse(BaseModel):
    citation: str
    chunk_id: str
    source:  str
    page_number: int
    text: str

class AnswerResponse(BaseModel):
    status: str
    answer: str
    sources: list[SourceResponse]


@app.get("/")
def home():

    return {
        "message": "Welcome to the PDF RAG Assistant API"
    }

@app.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):

    try:
        result = answer_question(request.question)
        if result["status"] != "success":

            raise HTTPException(
                status_code=503,
                detail=result["answer"]
            )

        return {
            "status": result["status"],
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except HTTPException:
        raise

    except Exception as error:
        print("API error:", error)

        raise HTTPException(
            status_code=500,
            detail="something went wrong while processing the question."
        )

    
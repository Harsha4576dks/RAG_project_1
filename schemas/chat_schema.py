
from pydantic import BaseModel, Field

class QuestionRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=2000
    )

class SourceResponse(BaseModel):

    citation: str
    chunk_id: str
    source: str
    page_number: int
    text: str

class AnswerResponse(BaseModel):

    status: str
    answer: str
    sources: list[SourceResponse]
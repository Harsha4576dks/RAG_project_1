from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers.chat import router as chat_router
from routers.documents import router as document_router

app = FastAPI(
    title="PDF RAG Assistant",
    description="Ask questions about PDF documents",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():

    return {
        "message": "PDF RAG Assistant API is running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }

app.include_router(chat_router)
app.include_router(document_router)
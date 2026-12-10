
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from app.ingestion import load_policies
from app.chunking import chunk_documents
from app.retrieval import retrieve_relevant_chunks
from app.generator import generate_answer
from app.config import TOP_K

app = FastAPI(
    title="Company Policy RAG Assistant",
    description="An AI assistant that answers questions using company policy documents.",
    version="1.0.0"
)


class QuestionRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1000)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={"error": "Question must contain between 1 and 1000 characters."}
    )


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/ask")
def ask_question(request: QuestionRequest):
    try:
        documents = load_policies()
        chunks = chunk_documents(documents)

        results = retrieve_relevant_chunks(
            request.question,
            chunks,
            top_k=TOP_K
        )

        response = generate_answer(request.question, results)
        response["question"] = request.question

        return response

    except Exception:
        return JSONResponse(
            status_code=500,
            content={"error": "An internal error occurred while processing your question."}
        )

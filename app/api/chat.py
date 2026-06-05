from fastapi import APIRouter
from pydantic import BaseModel

from services.retriever import retrieve_context
from app.services.memory import save_message, get_history
from app.services.rag_engine import generate_answer

router = APIRouter()

# Request model
class ChatRequest(BaseModel):
    session_id: str
    query: str


# FULL RAG ENDPOINT (THIS IS WHERE YOU PUT IT)
@router.post("/chat/query")
async def chat(request: ChatRequest):

    save_message(request.session_id, "user", request.query)

    history = get_history(request.session_id)

    context = retrieve_context(request.query)

    answer = generate_answer(
        query=request.query,
        context=context,
        history=history
    )

    save_message(request.session_id, "assistant", answer)

    return {
        "session_id": request.session_id,
        "answer": answer,
        "context_used": context
    }
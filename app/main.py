from fastapi import FastAPI

from app.api.chat import router as chat_router
from app.api.ingestion import router as ingestion_router
from app.api.booking import router as booking_router

app = FastAPI(title="RAG Backend System")

app.include_router(chat_router)
app.include_router(ingestion_router)
app.include_router(booking_router)


@app.get("/")
def health():
    return {"status": "running"}
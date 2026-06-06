from pydantic import BaseModel


class DocumentResponse(BaseModel):
    document_id: str
    filename: str
    chunk_strategy: str
    chunks: int
    message: str
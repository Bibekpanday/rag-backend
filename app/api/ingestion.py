import uuid
from fastapi import APIRouter, UploadFile, File, Form

from app.services.parser import extract_text
from app.services.chunking import recursive_chunk, paragraph_chunk
from app.services.embedding_service import embed
from app.services.vector_store import client
from app.db.postgres import SessionLocal
from app.models.document import Document

router = APIRouter()
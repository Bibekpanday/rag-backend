import json
from fastapi import APIRouter
from pydantic import BaseModel
from app.services.booking_agent import extract_booking_info
from app.db.postgres import SessionLocal
from app.models.booking import Booking
import uuid

router = APIRouter()
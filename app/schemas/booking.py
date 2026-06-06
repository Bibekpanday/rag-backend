from pydantic import BaseModel, EmailStr


class BookingRequest(BaseModel):
    message: str


class BookingResponse(BaseModel):
    name: str
    email: EmailStr
    interview_date: str
    interview_time: str
    message: str
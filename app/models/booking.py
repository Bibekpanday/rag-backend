from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import Time

from app.db.postgres import Base

class Booking(Base):

    __tablename__ = "bookings"

    id = Column(String, primary_key=True)

    name = Column(String)

    email = Column(String)

    interview_date = Column(Date)

    interview_time = Column(Time)
from sqlalchemy import Column, Integer, String, Text
from database import Base

class ParsedEmail(Base):
    __tablename__ = "parsed_emails"

    id = Column(Integer, primary_key=True)
    sender = Column(String)
    subject = Column(String)
    raw_body = Column(Text)
    rate = Column(String)
    equipment = Column(String)
    pickup = Column(String)
    dropoff = Column(String)

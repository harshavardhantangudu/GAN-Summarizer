from sqlalchemy import Column, Integer, Text, DateTime
from database import Base
import datetime

class Summary(Base):
    __tablename__ = "summaries"

    id = Column(Integer, primary_key=True, index=True)
    original_text = Column(Text)
    generated_summary = Column(Text)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
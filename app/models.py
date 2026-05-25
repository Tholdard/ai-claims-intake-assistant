from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String, Text

from app.database import Base


class ClaimAnalysis(Base):
    __tablename__ = "claim_analyses"

    id = Column(Integer, primary_key=True, index=True)
    claim_text = Column(Text, nullable=False)
    summary = Column(Text, nullable=False)
    claim_type = Column(String, nullable=False)
    urgency = Column(String, nullable=False)
    missing_fields = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)